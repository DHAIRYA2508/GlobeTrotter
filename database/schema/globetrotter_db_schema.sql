-- ============================================================================
-- GLOBETROTTER — COMPLETE DATABASE DDL SCHEMA
-- Target Database: globetrotter_db
-- Engine: MySQL 8.0+ / InnoDB / utf8mb4_unicode_ci
-- ============================================================================

CREATE DATABASE IF NOT EXISTS globetrotter_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE globetrotter_db;

-- Disable Foreign Key checks temporarily for clean setup
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------------------------------------------------------
-- 1. AUTHENTICATION & USERS MODULE
-- ----------------------------------------------------------------------------

-- Roles table
CREATE TABLE IF NOT EXISTS roles (
    RoleId VARCHAR(38) NOT NULL,
    RoleName VARCHAR(50) NOT NULL,
    Description VARCHAR(255) NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_roles PRIMARY KEY (RoleId),
    CONSTRAINT UQ_roles_RoleName UNIQUE (RoleName)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    UserId VARCHAR(38) NOT NULL,
    Username VARCHAR(50) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL,
    FirstName VARCHAR(50) NULL,
    LastName VARCHAR(50) NULL,
    PhoneNumber VARCHAR(30) NULL,
    City VARCHAR(100) NULL,
    Country VARCHAR(100) NULL,
    Bio TEXT NULL,
    ProfilePhotoPath VARCHAR(255) NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Active',
    CreatedBy VARCHAR(38) NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UpdatedBy VARCHAR(38) NULL,
    UpdatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT PK_users PRIMARY KEY (UserId),
    CONSTRAINT UQ_users_Username UNIQUE (Username),
    CONSTRAINT UQ_users_Email UNIQUE (Email),
    CONSTRAINT CK_users_Status CHECK (Status IN ('Active', 'Inactive', 'Deleted'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- User Roles Junction table
CREATE TABLE IF NOT EXISTS user_roles (
    UserId VARCHAR(38) NOT NULL,
    RoleId VARCHAR(38) NOT NULL,
    AssignedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_user_roles PRIMARY KEY (UserId, RoleId),
    CONSTRAINT FK_user_roles_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_user_roles_RoleId FOREIGN KEY (RoleId) REFERENCES roles(RoleId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- User Profiles table
CREATE TABLE IF NOT EXISTS user_profiles (
    UserId VARCHAR(38) NOT NULL,
    TravelStyle VARCHAR(50) NULL,
    EmergencyContactName VARCHAR(100) NULL,
    EmergencyContactPhone VARCHAR(30) NULL,
    PreferencesJSON JSON NULL,
    UpdatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT PK_user_profiles PRIMARY KEY (UserId),
    CONSTRAINT FK_user_profiles_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 2. MASTER TRAVEL CATALOG MODULE
-- ----------------------------------------------------------------------------

-- Countries table
CREATE TABLE IF NOT EXISTS countries (
    CountryId VARCHAR(38) NOT NULL,
    CountryCode CHAR(3) NOT NULL,
    CountryName VARCHAR(100) NOT NULL,
    CurrencyCode CHAR(3) NOT NULL DEFAULT 'USD',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_countries PRIMARY KEY (CountryId),
    CONSTRAINT UQ_countries_CountryCode UNIQUE (CountryCode),
    CONSTRAINT UQ_countries_CountryName UNIQUE (CountryName)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Cities table
CREATE TABLE IF NOT EXISTS cities (
    CityId VARCHAR(38) NOT NULL,
    CountryId VARCHAR(38) NOT NULL,
    CityName VARCHAR(100) NOT NULL,
    Region VARCHAR(100) NULL,
    Latitude DECIMAL(10, 8) NULL,
    Longitude DECIMAL(11, 8) NULL,
    Description TEXT NULL,
    HeroImagePath VARCHAR(255) NULL,
    IsPopular TINYINT(1) NOT NULL DEFAULT 0,
    Status VARCHAR(20) NOT NULL DEFAULT 'Active',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_cities PRIMARY KEY (CityId),
    CONSTRAINT UQ_cities_Country_City UNIQUE (CountryId, CityName),
    CONSTRAINT FK_cities_CountryId FOREIGN KEY (CountryId) REFERENCES countries(CountryId) ON DELETE RESTRICT,
    CONSTRAINT CK_cities_Status CHECK (Status IN ('Active', 'Inactive'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Activity Categories table
CREATE TABLE IF NOT EXISTS activity_categories (
    CategoryId VARCHAR(38) NOT NULL,
    CategoryName VARCHAR(50) NOT NULL,
    Description VARCHAR(255) NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_activity_categories PRIMARY KEY (CategoryId),
    CONSTRAINT UQ_activity_categories_CategoryName UNIQUE (CategoryName)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Master Activities table
CREATE TABLE IF NOT EXISTS activities (
    ActivityId VARCHAR(38) NOT NULL,
    CityId VARCHAR(38) NOT NULL,
    CategoryId VARCHAR(38) NOT NULL,
    Title VARCHAR(150) NOT NULL,
    Description TEXT NULL,
    EstimatedCost DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    DurationMinutes INT NOT NULL DEFAULT 60,
    ImagePath VARCHAR(255) NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Active',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_activities PRIMARY KEY (ActivityId),
    CONSTRAINT FK_activities_CityId FOREIGN KEY (CityId) REFERENCES cities(CityId) ON DELETE RESTRICT,
    CONSTRAINT FK_activities_CategoryId FOREIGN KEY (CategoryId) REFERENCES activity_categories(CategoryId) ON DELETE RESTRICT,
    CONSTRAINT CK_activities_Status CHECK (Status IN ('Active', 'Inactive'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 3. TRIPS & ITINERARY MODULE
-- ----------------------------------------------------------------------------

-- Trips table
CREATE TABLE IF NOT EXISTS trips (
    TripId VARCHAR(38) NOT NULL,
    OwnerId VARCHAR(38) NOT NULL,
    Title VARCHAR(150) NOT NULL,
    Description TEXT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    Budget DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    CoverImagePath VARCHAR(255) NULL,
    Visibility VARCHAR(20) NOT NULL DEFAULT 'Private',
    ShareToken VARCHAR(64) NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Draft',
    CreatedBy VARCHAR(38) NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UpdatedBy VARCHAR(38) NULL,
    UpdatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT PK_trips PRIMARY KEY (TripId),
    CONSTRAINT UQ_trips_ShareToken UNIQUE (ShareToken),
    CONSTRAINT FK_trips_OwnerId FOREIGN KEY (OwnerId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT CK_trips_Dates CHECK (EndDate >= StartDate),
    CONSTRAINT CK_trips_Visibility CHECK (Visibility IN ('Private', 'Shared', 'Public')),
    CONSTRAINT CK_trips_Status CHECK (Status IN ('Draft', 'Confirmed', 'Cancelled', 'Archived'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Trip Participants table
CREATE TABLE IF NOT EXISTS trip_participants (
    TripId VARCHAR(38) NOT NULL,
    UserId VARCHAR(38) NOT NULL,
    Role VARCHAR(20) NOT NULL DEFAULT 'Viewer',
    JoinedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_trip_participants PRIMARY KEY (TripId, UserId),
    CONSTRAINT FK_trip_participants_TripId FOREIGN KEY (TripId) REFERENCES trips(TripId) ON DELETE CASCADE,
    CONSTRAINT FK_trip_participants_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT CK_trip_participants_Role CHECK (Role IN ('Owner', 'Editor', 'Viewer'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Trip Stops table
CREATE TABLE IF NOT EXISTS trip_stops (
    StopId VARCHAR(38) NOT NULL,
    TripId VARCHAR(38) NOT NULL,
    CityId VARCHAR(38) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    SortOrder INT NOT NULL DEFAULT 1,
    Notes TEXT NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_trip_stops PRIMARY KEY (StopId),
    CONSTRAINT UQ_trip_stops_Trip_Order UNIQUE (TripId, SortOrder),
    CONSTRAINT FK_trip_stops_TripId FOREIGN KEY (TripId) REFERENCES trips(TripId) ON DELETE CASCADE,
    CONSTRAINT FK_trip_stops_CityId FOREIGN KEY (CityId) REFERENCES cities(CityId) ON DELETE RESTRICT,
    CONSTRAINT CK_trip_stops_Dates CHECK (EndDate >= StartDate)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Stop Accommodations table
CREATE TABLE IF NOT EXISTS stop_accommodations (
    AccommodationId VARCHAR(38) NOT NULL,
    StopId VARCHAR(38) NOT NULL,
    HotelName VARCHAR(150) NOT NULL,
    Address VARCHAR(255) NULL,
    CheckInDate DATE NOT NULL,
    CheckOutDate DATE NOT NULL,
    Cost DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    BookingReference VARCHAR(100) NULL,
    Notes TEXT NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Confirmed',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_stop_accommodations PRIMARY KEY (AccommodationId),
    CONSTRAINT FK_stop_accommodations_StopId FOREIGN KEY (StopId) REFERENCES trip_stops(StopId) ON DELETE CASCADE,
    CONSTRAINT CK_stop_accommodations_Dates CHECK (CheckOutDate >= CheckInDate)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Stop Travel Details table
CREATE TABLE IF NOT EXISTS stop_travel_details (
    TravelId VARCHAR(38) NOT NULL,
    DepartureStopId VARCHAR(38) NOT NULL,
    ArrivalStopId VARCHAR(38) NOT NULL,
    TransportType VARCHAR(30) NOT NULL DEFAULT 'Flight',
    DepartureTime DATETIME NOT NULL,
    ArrivalTime DATETIME NOT NULL,
    Carrier VARCHAR(100) NULL,
    BookingReference VARCHAR(100) NULL,
    Cost DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    Notes TEXT NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_stop_travel_details PRIMARY KEY (TravelId),
    CONSTRAINT FK_stop_travel_Departure FOREIGN KEY (DepartureStopId) REFERENCES trip_stops(StopId) ON DELETE CASCADE,
    CONSTRAINT FK_stop_travel_Arrival FOREIGN KEY (ArrivalStopId) REFERENCES trip_stops(StopId) ON DELETE CASCADE,
    CONSTRAINT CK_stop_travel_Dates CHECK (ArrivalTime >= DepartureTime),
    CONSTRAINT CK_stop_travel_Type CHECK (TransportType IN ('Flight', 'Train', 'Bus', 'Car', 'Ferry', 'Other'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Itinerary Days table
CREATE TABLE IF NOT EXISTS itinerary_days (
    DayId VARCHAR(38) NOT NULL,
    StopId VARCHAR(38) NOT NULL,
    DayNumber INT NOT NULL,
    Date DATE NOT NULL,
    Title VARCHAR(100) NULL,
    Notes TEXT NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_itinerary_days PRIMARY KEY (DayId),
    CONSTRAINT UQ_itinerary_days_Stop_Number UNIQUE (StopId, DayNumber),
    CONSTRAINT UQ_itinerary_days_Stop_Date UNIQUE (StopId, Date),
    CONSTRAINT FK_itinerary_days_StopId FOREIGN KEY (StopId) REFERENCES trip_stops(StopId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Itinerary Items table
CREATE TABLE IF NOT EXISTS itinerary_items (
    ItemId VARCHAR(38) NOT NULL,
    DayId VARCHAR(38) NOT NULL,
    MasterActivityId VARCHAR(38) NULL,
    CustomTitle VARCHAR(150) NOT NULL,
    Notes TEXT NULL,
    StartTime TIME NULL,
    EndTime TIME NULL,
    DurationMinutes INT NOT NULL DEFAULT 60,
    EstimatedCost DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    ActualCost DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    SequenceOrder INT NOT NULL DEFAULT 1,
    Status VARCHAR(20) NOT NULL DEFAULT 'Planned',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_itinerary_items PRIMARY KEY (ItemId),
    CONSTRAINT UQ_itinerary_items_Day_Sequence UNIQUE (DayId, SequenceOrder),
    CONSTRAINT FK_itinerary_items_DayId FOREIGN KEY (DayId) REFERENCES itinerary_days(DayId) ON DELETE CASCADE,
    CONSTRAINT FK_itinerary_items_MasterActivityId FOREIGN KEY (MasterActivityId) REFERENCES activities(ActivityId) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 4. FINANCIALS & EXPENSES MODULE
-- ----------------------------------------------------------------------------

-- Expense Categories table
CREATE TABLE IF NOT EXISTS expense_categories (
    ExpenseCategoryId VARCHAR(38) NOT NULL,
    CategoryName VARCHAR(50) NOT NULL,
    Description VARCHAR(255) NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_expense_categories PRIMARY KEY (ExpenseCategoryId),
    CONSTRAINT UQ_expense_categories_CategoryName UNIQUE (CategoryName)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Expenses table
CREATE TABLE IF NOT EXISTS expenses (
    ExpenseId VARCHAR(38) NOT NULL,
    TripId VARCHAR(38) NOT NULL,
    StopId VARCHAR(38) NULL,
    ItineraryItemId VARCHAR(38) NULL,
    ExpenseCategoryId VARCHAR(38) NOT NULL,
    PaidByUserId VARCHAR(38) NOT NULL,
    Title VARCHAR(150) NOT NULL,
    Amount DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    Currency CHAR(3) NOT NULL DEFAULT 'USD',
    ExpenseDate DATE NOT NULL,
    ReceiptImagePath VARCHAR(255) NULL,
    Notes TEXT NULL,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_expenses PRIMARY KEY (ExpenseId),
    CONSTRAINT FK_expenses_TripId FOREIGN KEY (TripId) REFERENCES trips(TripId) ON DELETE CASCADE,
    CONSTRAINT FK_expenses_StopId FOREIGN KEY (StopId) REFERENCES trip_stops(StopId) ON DELETE SET NULL,
    CONSTRAINT FK_expenses_ItineraryItemId FOREIGN KEY (ItineraryItemId) REFERENCES itinerary_items(ItemId) ON DELETE SET NULL,
    CONSTRAINT FK_expenses_ExpenseCategoryId FOREIGN KEY (ExpenseCategoryId) REFERENCES expense_categories(ExpenseCategoryId) ON DELETE RESTRICT,
    CONSTRAINT FK_expenses_PaidByUserId FOREIGN KEY (PaidByUserId) REFERENCES users(UserId) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 5. COMMUNITY & SOCIAL MODULE
-- ----------------------------------------------------------------------------

-- Community Posts table
CREATE TABLE IF NOT EXISTS community_posts (
    PostId VARCHAR(38) NOT NULL,
    UserId VARCHAR(38) NOT NULL,
    TripId VARCHAR(38) NULL,
    Title VARCHAR(150) NOT NULL,
    Content TEXT NOT NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Active',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UpdatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT PK_community_posts PRIMARY KEY (PostId),
    CONSTRAINT FK_community_posts_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_community_posts_TripId FOREIGN KEY (TripId) REFERENCES trips(TripId) ON DELETE SET NULL,
    CONSTRAINT CK_community_posts_Status CHECK (Status IN ('Active', 'Hidden', 'Deleted'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Post Images table
CREATE TABLE IF NOT EXISTS post_images (
    ImageId VARCHAR(38) NOT NULL,
    PostId VARCHAR(38) NOT NULL,
    ImagePath VARCHAR(255) NOT NULL,
    SortOrder INT NOT NULL DEFAULT 1,
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_post_images PRIMARY KEY (ImageId),
    CONSTRAINT FK_post_images_PostId FOREIGN KEY (PostId) REFERENCES community_posts(PostId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Post Likes table (Prevents Duplicate Likes via UNIQUE constraint)
CREATE TABLE IF NOT EXISTS post_likes (
    PostId VARCHAR(38) NOT NULL,
    UserId VARCHAR(38) NOT NULL,
    LikedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_post_likes PRIMARY KEY (PostId, UserId),
    CONSTRAINT FK_post_likes_PostId FOREIGN KEY (PostId) REFERENCES community_posts(PostId) ON DELETE CASCADE,
    CONSTRAINT FK_post_likes_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Post Comments table
CREATE TABLE IF NOT EXISTS post_comments (
    CommentId VARCHAR(38) NOT NULL,
    PostId VARCHAR(38) NOT NULL,
    UserId VARCHAR(38) NOT NULL,
    ParentCommentId VARCHAR(38) NULL,
    Content TEXT NOT NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Active',
    CreatedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_post_comments PRIMARY KEY (CommentId),
    CONSTRAINT FK_post_comments_PostId FOREIGN KEY (PostId) REFERENCES community_posts(PostId) ON DELETE CASCADE,
    CONSTRAINT FK_post_comments_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_post_comments_Parent FOREIGN KEY (ParentCommentId) REFERENCES post_comments(CommentId) ON DELETE CASCADE,
    CONSTRAINT CK_post_comments_Status CHECK (Status IN ('Active', 'Hidden', 'Deleted'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 6. SAVED / FAVORITES MODULE (EXPLICIT JUNCTION TABLES)
-- ----------------------------------------------------------------------------

-- Saved Cities
CREATE TABLE IF NOT EXISTS user_saved_cities (
    UserId VARCHAR(38) NOT NULL,
    CityId VARCHAR(38) NOT NULL,
    SavedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_user_saved_cities PRIMARY KEY (UserId, CityId),
    CONSTRAINT FK_user_saved_cities_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_user_saved_cities_CityId FOREIGN KEY (CityId) REFERENCES cities(CityId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Saved Activities
CREATE TABLE IF NOT EXISTS user_saved_activities (
    UserId VARCHAR(38) NOT NULL,
    ActivityId VARCHAR(38) NOT NULL,
    SavedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_user_saved_activities PRIMARY KEY (UserId, ActivityId),
    CONSTRAINT FK_user_saved_activities_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_user_saved_activities_ActivityId FOREIGN KEY (ActivityId) REFERENCES activities(ActivityId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Saved Trips
CREATE TABLE IF NOT EXISTS user_saved_trips (
    UserId VARCHAR(38) NOT NULL,
    TripId VARCHAR(38) NOT NULL,
    SavedOn DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT PK_user_saved_trips PRIMARY KEY (UserId, TripId),
    CONSTRAINT FK_user_saved_trips_UserId FOREIGN KEY (UserId) REFERENCES users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_user_saved_trips_TripId FOREIGN KEY (TripId) REFERENCES trips(TripId) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 7. PERFORMANCE INDEXES
-- ----------------------------------------------------------------------------

CREATE INDEX IDX_users_Status_CreatedOn ON users(Status, CreatedOn);
CREATE INDEX IDX_cities_CityName_IsPopular ON cities(CityName, IsPopular);
CREATE INDEX IDX_activities_CityId_CategoryId ON activities(CityId, CategoryId);
CREATE INDEX IDX_trips_OwnerId_Status ON trips(OwnerId, Status, StartDate, EndDate);
CREATE INDEX IDX_trips_ShareToken ON trips(ShareToken);
CREATE INDEX IDX_trip_stops_TripId_SortOrder ON trip_stops(TripId, SortOrder);
CREATE INDEX IDX_itinerary_items_DayId_Sequence ON itinerary_items(DayId, SequenceOrder);
CREATE INDEX IDX_expenses_TripId_Category_Date ON expenses(TripId, ExpenseCategoryId, ExpenseDate);
CREATE INDEX IDX_community_posts_Status_CreatedOn ON community_posts(Status, CreatedOn);

SET FOREIGN_KEY_CHECKS = 1;
