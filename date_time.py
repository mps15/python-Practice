import datetime

x = datetime.datetime.now()

print(x)

print(x.strftime("%Y"))

print(x.strftime("%A"))
print(x.strftime("%a"))

print(x.strftime("%B"))  #month 
print(x.strftime("%b"))

print(x.strftime("%m"))  #month in number---

print(x.strftime("%H"))  # Hour in 24 hour----

print(x.strftime("%I"))  # Hour in 12 hour

print(x.strftime("%p"))

print(x.strftime("%d - %m - %Y"))  # 

print(x.strftime("%H:%M:%S %p"))

print(x.strftime("%x"))
print(x.strftime("%X"))