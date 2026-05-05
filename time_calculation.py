total_seconds = int(input('Enter the total number of seconds: '))
print(total_seconds)
print(type(total_seconds))

#Constant Variables
ONE_HOUR = 3600
ONE_MINUTE = 60

total_hours = total_seconds // ONE_HOUR
remaining_seconds = total_seconds % ONE_HOUR
print('Number of hours from your input seconds', total_hours, 'hr')
minutes = remaining_seconds // ONE_MINUTE
print('Minute', minutes) 
seconds = remaining_seconds % 60 
print('seconds', seconds) 
print(f"Total {total_seconds} seconds is equal to: {total_hours}hr, {minutes}m, {seconds}s")  