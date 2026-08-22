import sys
from datetime import datetime, date, timedelta
from app.core.database import SessionLocal
from app.models.user import User, UserProfile
from app.models.trip import Trip, TripParticipant, TripStop, StopAccommodation, StopTravelDetail
from app.models.itinerary import ItineraryDay, ItineraryItem
from app.models.expense import Expense, ExpenseCategory
from app.models.community import CommunityPost, PostImage, PostLike, PostComment
from app.models.saved import UserSavedCity, UserSavedActivity, UserSavedTrip
from app.auth.jwt import get_password_hash

def push_sample_transactional_data():
    db = SessionLocal()
    try:
        print("Starting transactional data injection into all 21 tables...")

        # 1. Create a traveler user (Table: users)
        username = "traveler_val"
        email = "traveler.val@example.com"
        user = db.query(User).filter(User.Username == username).first()
        if not user:
            user = User(
                Username=username,
                Email=email,
                PasswordHash=get_password_hash("TravelerPassword123#"),
                FirstName="Val",
                LastName="Traveler",
                PhoneNumber="+1-555-987-6543",
                City="San Francisco",
                Country="USA",
                Bio="Adventure traveler and food lover.",
                Status="Active"
            )
            db.add(user)
            db.flush() # Generates UserId
            print(f"1. Created user: {username} (ID: {user.UserId})")
        else:
            print(f"1. User already exists: {username} (ID: {user.UserId})")

        # 2. Create user profile (Table: user_profiles)
        profile = db.query(UserProfile).filter(UserProfile.UserId == user.UserId).first()
        if not profile:
            profile = UserProfile(
                UserId=user.UserId,
                TravelStyle="Adventure",
                EmergencyContactName="Jane Doe",
                EmergencyContactPhone="+1-555-019-9234",
                PreferencesJSON="{}"
            )
            db.add(profile)
            db.flush()
            print("2. Created user profile.")
        else:
            print("2. User profile already exists.")

        # 3. Create a trip (Table: trips)
        trip_title = "European Grand Tour"
        trip = db.query(Trip).filter(Trip.OwnerId == user.UserId, Trip.Title == trip_title).first()
        if not trip:
            trip = Trip(
                OwnerId=user.UserId,
                Title=trip_title,
                Description="Exploring Paris and Rome.",
                StartDate=date(2026, 9, 1),
                EndDate=date(2026, 9, 15),
                Budget=6000.00,
                Currency="USD",
                Visibility="Public",
                Status="Draft"
            )
            db.add(trip)
            db.flush() # Generates TripId
            print(f"3. Created trip: {trip_title} (ID: {trip.TripId})")
        else:
            print(f"3. Trip already exists: {trip_title} (ID: {trip.TripId})")

        # 4. Create trip participant (Table: trip_participants)
        participant = db.query(TripParticipant).filter(
            TripParticipant.TripId == trip.TripId, 
            TripParticipant.UserId == user.UserId
        ).first()
        if not participant:
            participant = TripParticipant(
                TripId=trip.TripId,
                UserId=user.UserId,
                Role="Owner",
                JoinedOn=datetime.utcnow()
            )
            db.add(participant)
            db.flush()
            print("4. Created trip participant (Owner).")
        else:
            print("4. Trip participant already exists.")

        # 5. Add two stops (Table: trip_stops)
        # Paris Stop
        stop1 = db.query(TripStop).filter(TripStop.TripId == trip.TripId, TripStop.CityId == "city-par-001").first()
        if not stop1:
            stop1 = TripStop(
                TripId=trip.TripId,
                CityId="city-par-001",
                StartDate=date(2026, 9, 1),
                EndDate=date(2026, 9, 7),
                SortOrder=1,
                Notes="First stop in France"
            )
            db.add(stop1)
            db.flush()
            print("5a. Added Trip Stop 1: Paris.")
        else:
            print("5a. Trip Stop 1 already exists.")

        # Rome Stop
        stop2 = db.query(TripStop).filter(TripStop.TripId == trip.TripId, TripStop.CityId == "city-rom-002").first()
        if not stop2:
            stop2 = TripStop(
                TripId=trip.TripId,
                CityId="city-rom-002",
                StartDate=date(2026, 9, 8),
                EndDate=date(2026, 9, 15),
                SortOrder=2,
                Notes="Second stop in Italy"
            )
            db.add(stop2)
            db.flush()
            print("5b. Added Trip Stop 2: Rome.")
        else:
            print("5b. Trip Stop 2 already exists.")

        # 6. Add accommodation for Paris stop (Table: stop_accommodations)
        acc = db.query(StopAccommodation).filter(StopAccommodation.StopId == stop1.StopId).first()
        if not acc:
            acc = StopAccommodation(
                StopId=stop1.StopId,
                HotelName="Hotel de Paris",
                CheckInDate=date(2026, 9, 1),
                CheckOutDate=date(2026, 9, 7),
                Cost=1200.00,
                Currency="USD",
                BookingReference="PAR-CONF-77",
                Status="Confirmed"
            )
            db.add(acc)
            db.flush()
            print("6. Added Stop Accommodation: Hotel de Paris.")
        else:
            print("6. Stop Accommodation already exists.")

        # 7. Add travel details between stops (Table: stop_travel_details)
        travel = db.query(StopTravelDetail).filter(StopTravelDetail.DepartureStopId == stop1.StopId).first()
        if not travel:
            travel = StopTravelDetail(
                DepartureStopId=stop1.StopId,
                ArrivalStopId=stop2.StopId,
                TransportType="Flight",
                Carrier="Air France",
                BookingReference="AF-992",
                DepartureTime=datetime(2026, 9, 8, 10, 0),
                ArrivalTime=datetime(2026, 9, 8, 12, 0),
                Cost=250.00,
                Currency="USD",
                Notes="Confirmed flight booking"
            )
            db.add(travel)
            db.flush()
            print("7. Added Stop Travel Detail: Paris -> Rome Flight.")
        else:
            print("7. Stop Travel Detail already exists.")

        # 8. Create itinerary day (Table: itinerary_days)
        it_day = db.query(ItineraryDay).filter(ItineraryDay.StopId == stop1.StopId, ItineraryDay.DayNumber == 1).first()
        if not it_day:
            it_day = ItineraryDay(
                StopId=stop1.StopId,
                DayNumber=1,
                Date=date(2026, 9, 1),
                Title="Eiffel Tower Day"
            )
            db.add(it_day)
            db.flush()
            print("8. Created Itinerary Day 1.")
        else:
            print("8. Itinerary Day 1 already exists.")

        # 9. Create itinerary item (Table: itinerary_items)
        it_item = db.query(ItineraryItem).filter(ItineraryItem.DayId == it_day.DayId).first()
        if not it_item:
            it_item = ItineraryItem(
                DayId=it_day.DayId,
                MasterActivityId="act-par-001",
                CustomTitle="Eiffel Tower Sunset Tour",
                Notes="Sunset entry tickets booked",
                StartTime=datetime(2026, 9, 1, 18, 0).time(),
                DurationMinutes=180,
                EstimatedCost=45.00,
                ActualCost=45.00,
                Currency="USD",
                SequenceOrder=1,
                Status="Planned"
            )
            db.add(it_item)
            db.flush()
            print("9. Created Itinerary Item: Eiffel Tower Sunset Tour.")
        else:
            print("9. Itinerary Item already exists.")

        # 10. Log an expense (Table: expenses)
        # Find Food category
        food_cat = db.query(ExpenseCategory).filter(ExpenseCategory.CategoryName == "Food & Dining").first()
        food_cat_id = food_cat.ExpenseCategoryId if food_cat else "cat-exp-003"
        
        expense = db.query(Expense).filter(Expense.TripId == trip.TripId, Expense.Title == "Welcome Dinner").first()
        if not expense:
            expense = Expense(
                TripId=trip.TripId,
                ExpenseCategoryId=food_cat_id,
                PaidByUserId=user.UserId,
                Title="Welcome Dinner",
                Amount=120.00,
                Currency="USD",
                ExpenseDate=date(2026, 9, 1),
                Notes="Traditional French Bistro"
            )
            db.add(expense)
            db.flush()
            print("10. Logged Expense: Welcome Dinner.")
        else:
            print("10. Expense already exists.")

        # 11. Create community post (Table: community_posts)
        post = db.query(CommunityPost).filter(CommunityPost.UserId == user.UserId, CommunityPost.Title == "My Trip Plan to Europe").first()
        if not post:
            post = CommunityPost(
                UserId=user.UserId,
                Title="My Trip Plan to Europe",
                Content="Check out my Paris-Rome stops! Excited for Eiffel Tower sunset.",
                Status="Active",
                CreatedOn=datetime.utcnow()
            )
            db.add(post)
            db.flush()
            print(f"11. Created community post (ID: {post.PostId})")
        else:
            print(f"11. Community post already exists (ID: {post.PostId})")

        # 12. Create post image (Table: post_images)
        img = db.query(PostImage).filter(PostImage.PostId == post.PostId).first()
        if not img:
            img = PostImage(
                PostId=post.PostId,
                ImagePath="https://images.unsplash.com/photo-1502602898657-3e91760cbb34",
                SortOrder=1,
                CreatedOn=datetime.utcnow()
            )
            db.add(img)
            db.flush()
            print("12. Added post image.")
        else:
            print("12. Post image already exists.")

        # 13. Create post like (Table: post_likes)
        like = db.query(PostLike).filter(PostLike.PostId == post.PostId, PostLike.UserId == user.UserId).first()
        if not like:
            like = PostLike(
                PostId=post.PostId,
                UserId=user.UserId,
                LikedOn=datetime.utcnow()
            )
            db.add(like)
            db.flush()
            print("13. Created post like.")
        else:
            print("13. Post like already exists.")

        # 14. Create post comment (Table: post_comments)
        comment = db.query(PostComment).filter(PostComment.PostId == post.PostId, PostComment.UserId == user.UserId).first()
        if not comment:
            comment = PostComment(
                PostId=post.PostId,
                UserId=user.UserId,
                ParentCommentId=None,
                Content="Awesome schedule! Have fun!",
                Status="Active",
                CreatedOn=datetime.utcnow()
            )
            db.add(comment)
            db.flush()
            print("14. Created post comment.")
        else:
            print("14. Post comment already exists.")

        # 15. Save a city (Table: user_saved_cities)
        saved_city = db.query(UserSavedCity).filter(
            UserSavedCity.UserId == user.UserId,
            UserSavedCity.CityId == "city-rom-002"
        ).first()
        if not saved_city:
            saved_city = UserSavedCity(
                UserId=user.UserId,
                CityId="city-rom-002",
                SavedOn=datetime.utcnow()
            )
            db.add(saved_city)
            db.flush()
            print("15. Saved city: Rome.")
        else:
            print("15. Saved city already exists.")

        # 16. Save an activity (Table: user_saved_activities)
        saved_act = db.query(UserSavedActivity).filter(
            UserSavedActivity.UserId == user.UserId,
            UserSavedActivity.ActivityId == "act-par-001"
        ).first()
        if not saved_act:
            saved_act = UserSavedActivity(
                UserId=user.UserId,
                ActivityId="act-par-001",
                SavedOn=datetime.utcnow()
            )
            db.add(saved_act)
            db.flush()
            print("16. Saved activity: Eiffel Tower Tour.")
        else:
            print("16. Saved activity already exists.")

        # 17. Save a trip (Table: user_saved_trips)
        saved_trip = db.query(UserSavedTrip).filter(
            UserSavedTrip.UserId == user.UserId,
            UserSavedTrip.TripId == trip.TripId
        ).first()
        if not saved_trip:
            saved_trip = UserSavedTrip(
                UserId=user.UserId,
                TripId=trip.TripId,
                SavedOn=datetime.utcnow()
            )
            db.add(saved_trip)
            db.flush()
            print("17. Saved trip: European Grand Tour.")
        else:
            print("17. Saved trip already exists.")

        db.commit()
        print("\nSUCCESS! Successfully inserted valid entries into all transactional database tables!")
        
    except Exception as e:
        db.rollback()
        print(f"\nERROR: Failed to push sample transactional data: {e}")
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    push_sample_transactional_data()
