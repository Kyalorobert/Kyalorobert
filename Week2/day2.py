#Adding, Removing and Sorting

#Append() adds one item to the  end list
skills = ["welding", "tilting", "upholstery"]
print("Before:", skills)

skills.append("phone repair")
print("After:", skills)
skills.append("graphic design")
print("Final:", skills)

#Insert() adds item at a specific position. Everything after it shifts one place to the right. 
skills = ["welding", "tilting", "upholstery"]
skills.insert(1, "copywriting")
print("After:", skills)
skills.insert(-2, "boxing")
print("Final:", skills)

#Remove() deletes the first item in the list that matches the value you give it.
habits = [" 8 glasses of water", "cold shower", "OMAD fast", "workout"]
print("Before:", habits)
habits.remove("cold shower")
print("After:", habits)

#pop() removes an item by its index position and gives you back the item it removed. with no index it removes the last item
weekly_steps = [9200,10500, 8800, 11000, 7600]
removed = weekly_steps.pop()
print("Removed:", removed)
print("After:", weekly_steps)

#Sort() rearranges a list in ascending order
weekly_steps = [9200, 7400,10500, 8800, 6900,11000, 7600, 9400, 10200]
print("Unsorted:", weekly_steps)

weekly_steps.sort()
print("Sorted low to high:", weekly_steps)

#Sort high to low by passing reverse=True
weekly_steps.sort(reverse=True)
print("Sorted high to low:", weekly_steps)

#reverse() flips the order of the list without sorting it. it just turns the list backwards
skills = ["welding", "tilting", "upholstery", "phone repair"]
skills.reverse()
print(skills)

#index() returns the position of the first matching value. Use it when you know an item in the list and you need to know where it sits.
habits = [" 8 glasses of water", "cold shower", "OMAD fast", "workout"]
position = habits.index("OMAD fast")
print("OMAD fast is at position:", position)

#count - counts how many times a specific value appears in the list.
daily_results= ["hit", "miss", "hit", "miss", "hit", "hit"]
hit_count = daily_results.count("hit")
miss_count = daily_results.count("miss")
print("Days goal hit:", hit_count)
print ("Days missed:", miss_count)

#Exercise
steps = [8800, 6500, 11000, 9200, 7300]
steps.append(10500)
print("Steps added:", steps)
steps.remove(6500)
steps.sort(reverse=True),

print("Final list:", steps)

high_days = 0
for s in steps:
    if s >= 9000:
        high_days += 1
print("Days over 9000 steps:",high_days)