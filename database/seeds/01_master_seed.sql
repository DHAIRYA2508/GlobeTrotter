-- ============================================================================
-- GLOBETROTTER — MASTER SEED DATA
-- Target Database: globetrotter_db
-- ============================================================================

USE globetrotter_db;

-- 1. Roles
INSERT INTO roles (RoleId, RoleName, Description) VALUES
('role-admin-001', 'Admin', 'Platform administrator with full management permissions'),
('role-user-002', 'User', 'Standard traveler user account')
ON DUPLICATE KEY UPDATE RoleName=VALUES(RoleName);

-- 2. Activity Categories
INSERT INTO activity_categories (CategoryId, CategoryName, Description) VALUES
('cat-act-001', 'Sightseeing & Landmarks', 'Iconic monuments, historical landmarks, and scenic viewpoints'),
('cat-act-002', 'Food & Dining', 'Local culinary tours, fine dining, street food, and wine tasting'),
('cat-act-003', 'Arts & Culture', 'Museums, galleries, theater, historical walks, and music events'),
('cat-act-004', 'Outdoor & Adventure', 'Hiking, water sports, day excursions, and parks'),
('cat-act-005', 'Shopping & Leisure', 'Boutiques, local markets, shopping centers, and spas')
ON DUPLICATE KEY UPDATE CategoryName=VALUES(CategoryName);

-- 3. Expense Categories
INSERT INTO expense_categories (ExpenseCategoryId, CategoryName, Description) VALUES
('cat-exp-001', 'Accommodation', 'Hotels, resorts, hostels, and Airbnb rentals'),
('cat-exp-002', 'Transportation', 'Flights, trains, buses, car rentals, and taxis/ride-shares'),
('cat-exp-003', 'Food & Dining', 'Breakfast, lunch, dinner, drinks, and snacks'),
('cat-exp-004', 'Activities & Sightseeing', 'Tour tickets, museum passes, and entry fees'),
('cat-exp-005', 'Shopping & Miscellaneous', 'Souvenirs, gifts, emergency expenses, and luggage')
ON DUPLICATE KEY UPDATE CategoryName=VALUES(CategoryName);

-- 4. Countries
INSERT INTO countries (CountryId, CountryCode, CountryName, CurrencyCode) VALUES
('cntry-fra-001', 'FRA', 'France', 'EUR'),
('cntry-ita-002', 'ITA', 'Italy', 'EUR'),
('cntry-gbr-003', 'GBR', 'United Kingdom', 'GBP'),
('cntry-usa-004', 'USA', 'United States', 'USD'),
('cntry-jpn-005', 'JPN', 'Japan', 'JPY'),
('cntry-ind-006', 'IND', 'India', 'INR'),
('cntry-are-007', 'ARE', 'United Arab Emirates', 'AED'),
('cntry-sgp-008', 'SGP', 'Singapore', 'SGD'),
('cntry-esp-009', 'ESP', 'Spain', 'EUR')
ON DUPLICATE KEY UPDATE CountryName=VALUES(CountryName);

-- 5. Cities
INSERT INTO cities (CityId, CountryId, CityName, Region, Latitude, Longitude, Description, HeroImagePath, IsPopular, Status) VALUES
('city-par-001', 'cntry-fra-001', 'Paris', 'Île-de-France', 48.856614, 2.352222, 'The City of Light, famous for romance, art, cuisine, and fashion.', 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34', 1, 'Active'),
('city-rom-002', 'cntry-ita-002', 'Rome', 'Lazio', 41.902783, 12.496366, 'The Eternal City, rich with ancient history, architecture, and gelato.', 'https://images.unsplash.com/photo-1552832230-c0197dd311b5', 1, 'Active'),
('city-lon-003', 'cntry-gbr-003', 'London', 'Greater London', 51.507351, -0.127758, 'A global metropolis known for Big Ben, royal parks, and theater.', 'https://images.unsplash.com/photo-1513635269975-59663e0ac1ad', 1, 'Active'),
('city-tok-004', 'cntry-jpn-005', 'Tokyo', 'Kanto', 35.6762, 139.6503, 'A vibrant neon metropolis blending tradition with cutting-edge tech.', 'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf', 1, 'Active'),
('city-nyc-005', 'cntry-usa-004', 'New York', 'New York State', 40.712776, -74.005974, 'The Big Apple, featuring Times Square, Central Park, and Broadway.', 'https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9', 1, 'Active'),
('city-dxb-006', 'cntry-are-007', 'Dubai', 'Dubai Emirate', 25.204849, 55.270783, 'Modern luxury oasis known for skyscraper skylines and desert dunes.', 'https://images.unsplash.com/photo-1512453979798-5ea266f8880c', 1, 'Active'),
('city-mum-007', 'cntry-ind-006', 'Mumbai', 'Maharashtra', 19.076090, 72.877426, 'The City of Dreams, financial center, Bollywood, and Marine Drive.', 'https://images.unsplash.com/photo-1570168007204-dfb528c6958f', 1, 'Active'),
('city-sgp-008', 'cntry-sgp-008', 'Singapore', 'Central Region', 1.352083, 103.819836, 'Garden city state famous for Marina Bay Sands and culinary delights.', 'https://images.unsplash.com/photo-1525625293386-3f8f99389edd', 1, 'Active'),
('city-bcn-009', 'cntry-esp-009', 'Barcelona', 'Catalonia', 41.385064, 2.173403, 'Mediterranean charm, Gaudi architecture, and vibrant beach life.', 'https://images.unsplash.com/photo-1539037116277-4db20889f2d4', 1, 'Active')
ON DUPLICATE KEY UPDATE CityName=VALUES(CityName);

-- 6. Master Activities
INSERT INTO activities (ActivityId, CityId, CategoryId, Title, Description, EstimatedCost, Currency, DurationMinutes, ImagePath, Status) VALUES
('act-par-001', 'city-par-001', 'cat-act-001', 'Eiffel Tower Sunset Tour', 'Visit the iconic Eiffel Tower at sunset with summit access.', 45.00, 'EUR', 180, 'https://images.unsplash.com/photo-1511739001486-6bfe10ce785f', 'Active'),
('act-par-002', 'city-par-001', 'cat-act-003', 'Louvre Museum Masterpieces Pass', 'Guided tour of the Mona Lisa, Venus de Milo, and Winged Victory.', 35.00, 'EUR', 240, 'https://images.unsplash.com/photo-1565099824688-e93eb20fe622', 'Active'),
('act-rom-001', 'city-rom-002', 'cat-act-001', 'Colosseum & Roman Forum Fast-Track', 'Skip-the-line guided entrance into the Colosseum arena.', 40.00, 'EUR', 180, 'https://images.unsplash.com/photo-1552832230-c0197dd311b5', 'Active'),
('act-rom-002', 'city-rom-002', 'cat-act-002', 'Trastevere Food & Wine Walking Tour', 'Sample authentic Roman pasta, pinsa, and wine with a local guide.', 65.00, 'EUR', 210, 'https://images.unsplash.com/photo-1533105079780-92b9be482077', 'Active'),
('act-lon-001', 'city-lon-003', 'cat-act-001', 'Tower of London & Crown Jewels', 'Explore royal history and see the spectacular Crown Jewels.', 32.00, 'GBP', 180, 'https://images.unsplash.com/photo-1513635269975-59663e0ac1ad', 'Active'),
('act-tok-001', 'city-tok-004', 'cat-act-001', 'Senso-ji Temple & Asakusa Walk', 'Historic temple walk and traditional souvenir shopping.', 0.00, 'JPY', 120, 'https://images.unsplash.com/photo-1503899036084-c55cdd92da26', 'Active')
ON DUPLICATE KEY UPDATE Title=VALUES(Title);

-- 7. Demo Seed Users (Password: Password123# hashed via bcrypt)
INSERT INTO users (UserId, Username, Email, PasswordHash, FirstName, LastName, City, Country, Status) VALUES
('usr-admin-001', 'admin_dhairya', 'admin@globetrotter.com', '$2b$12$WF7MOT.eRP5DCef76o771ObM/soQzb2TGKvzhXKgfXNanhzPxN/zm', 'Dhairya', 'Admin', 'Mumbai', 'India', 'Active'),
('usr-traveler-002', 'traveler_dhruv', 'dhruv@globetrotter.com', '$2b$12$WF7MOT.eRP5DCef76o771ObM/soQzb2TGKvzhXKgfXNanhzPxN/zm', 'Dhruv', 'Rathod', 'London', 'United Kingdom', 'Active')
ON DUPLICATE KEY UPDATE Email=VALUES(Email);

-- Assign User Roles
INSERT INTO user_roles (UserId, RoleId) VALUES
('usr-admin-001', 'role-admin-001'),
('usr-traveler-002', 'role-user-002')
ON DUPLICATE KEY UPDATE RoleId=VALUES(RoleId);
