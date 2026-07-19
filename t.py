stPos = int(input())
endPos = int(input())
hopLen  = int(input())
choice = int(input())
status = 0
list = []

dist = abs(endPos-stPos)
bigSteps = int(dist/hopLen)
bigStepsPlusOne = bigSteps + 1


if abs(dist-bigSteps*hopLen) <= abs(dist-bigStepsPlusOne*hopLen):
    list.append(bigSteps+int(dist%hopLen))
    list.append(bigStepsPlusOne+abs(dist-bigStepsPlusOne*hopLen))
else:
    list.append(bigStepsPlusOne+abs(dist-bigStepsPlusOne*hopLen))
    list.append(bigSteps+int(dist%hopLen))

if choice == 1 or list[0] == list[1]:
    print(list[0])
elif choice == 2:
    print(list[1])

