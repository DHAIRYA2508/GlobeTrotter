-- ============================================================================
-- GLOBETROTTER — ANALYTICS VIEWS
-- Target Database: globetrotter_db
-- ============================================================================

USE globetrotter_db;

-- 1. Popular Cities View (Counts distinct trip stops per city)
CREATE OR REPLACE VIEW vw_admin_popular_cities AS
SELECT 
    c.CityId,
    c.CityName,
    co.CountryName,
    c.IsPopular,
    COUNT(DISTINCT ts.StopId) AS TotalTripStops,
    COUNT(DISTINCT ts.TripId) AS UniqueTripsVisited,
    COUNT(DISTINCT usc.UserId) AS UserBookmarkCount
FROM cities c
INNER JOIN countries co ON c.CountryId = co.CountryId
LEFT JOIN trip_stops ts ON c.CityId = ts.CityId
LEFT JOIN user_saved_cities usc ON c.CityId = usc.CityId
GROUP BY c.CityId, c.CityName, co.CountryName, c.IsPopular;

-- 2. Popular Activities View (Counts itinerary references and bookmarks)
CREATE OR REPLACE VIEW vw_admin_popular_activities AS
SELECT 
    a.ActivityId,
    a.Title AS ActivityTitle,
    c.CityName,
    ac.CategoryName,
    a.EstimatedCost,
    a.Currency,
    COUNT(DISTINCT ii.ItemId) AS TimesAddedToItineraries,
    COUNT(DISTINCT usa.UserId) AS UserBookmarkCount
FROM activities a
INNER JOIN cities c ON a.CityId = c.CityId
INNER JOIN activity_categories ac ON a.CategoryId = ac.CategoryId
LEFT JOIN itinerary_items ii ON a.ActivityId = ii.MasterActivityId
LEFT JOIN user_saved_activities usa ON a.ActivityId = usa.ActivityId
GROUP BY a.ActivityId, a.Title, c.CityName, ac.CategoryName, a.EstimatedCost, a.Currency;

-- 3. Monthly Trip Trends View
CREATE OR REPLACE VIEW vw_admin_trip_trends AS
SELECT 
    DATE_FORMAT(t.CreatedOn, '%Y-%m') AS CreationMonth,
    t.Status AS TripStatus,
    COUNT(t.TripId) AS TotalTripsCreated,
    SUM(t.Budget) AS TotalBudgetSum,
    AVG(t.Budget) AS AverageBudgetPerTrip
FROM trips t
GROUP BY DATE_FORMAT(t.CreatedOn, '%Y-%m'), t.Status;

-- 4. User Engagement Summary View
CREATE OR REPLACE VIEW vw_admin_user_engagement AS
SELECT 
    u.UserId,
    u.Username,
    u.Email,
    COUNT(DISTINCT t.TripId) AS TotalTripsCreated,
    COUNT(DISTINCT cp.PostId) AS TotalCommunityPosts,
    COUNT(DISTINCT pl.PostId) AS TotalPostsLiked,
    COUNT(DISTINCT pc.CommentId) AS TotalCommentsMade
FROM users u
LEFT JOIN trips t ON u.UserId = t.OwnerId
LEFT JOIN community_posts cp ON u.UserId = cp.UserId
LEFT JOIN post_likes pl ON u.UserId = pl.UserId
LEFT JOIN post_comments pc ON u.UserId = pc.UserId
GROUP BY u.UserId, u.Username, u.Email;
