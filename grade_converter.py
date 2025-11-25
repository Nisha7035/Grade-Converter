#   marks to grade converter with motivation

print("📚 welcome to the grade converter!")


marks = int(input("enter your marks(0,100):"))

if marks<0 or marks >100:
    print("❌invalid marks!")
else:
    if marks >=90:
        grade = 'A'
        message = "🌟Excellent work keep it up!"
    elif marks >= 80:
        grade = 'B'
        message = "👍good job! you are doing great"
    elif marks >= 70:
        grade = 'C'
        message = "😊nice! a little more effort will take you far"
    elif marks >= 60:
        grade = 'D'
        message = "📘keep pushing! you can improve!"
    else:
        grade = 'F'
        message = "💪 don`t give up . learn from mistakes and bounce back stronger!"
print(f"📊your grade:{grade}")
print(f"motivation: {message}")
