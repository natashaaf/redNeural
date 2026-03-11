import math

input = 1
outputDesire = 0
bias = 1
biasWeight = 0.5

inputWeight = 0.5
learningRate = 0.1

def activation (sum):
    if sum >= 0:
        return 1
    else:        
        return 0

print ("Input: " + str(input), " Desired Output: " + str(outputDesire))    
error = math.inf
iteration = 0
maxIterations = 100  # Límite de seguridad

while not error == 0 and iteration < maxIterations:
    iteration += 1

    print ("#####Iteración ##### " + str(iteration))
    print ("Peso: " + str(inputWeight))
    sum = (input * inputWeight) + (bias * biasWeight)

    output = activation (sum)

    print ("Output: " + str(output))   

    error = outputDesire - output

    print ("Error: " + str(error))


    if not error == 0:
        inputWeight = inputWeight + (learningRate * input * error)
        biasWeight = biasWeight + (learningRate * bias * error)

if error == 0:
    print ("La red aprendió en " + str(iteration) + " iteraciones.")
else:
    print ("No se logró el aprendizaje en " + str(maxIterations) + " iteraciones.")    