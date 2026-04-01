ratings = [5,4,3,6,2,1,0,5,4]

# Remove invalid
ratings = [r for r in ratings if 1 <= r <= 5]

# Average
avg = sum(ratings)/len(ratings)
print("Average Rating:", avg)

# 5 star count
print("5 Star Ratings:", ratings.count(5))

# Sort ascending
ratings.sort()
print("Sorted Ratings:", ratings)