import numpy as np

#Function to simulate throwing a die n times using numpy
def throw_die(n):
  return np.random.randint(1,7,n)

#Function to simulate theoritical probability
def calculate_probability(throws):
  count=np.bincount(throws,minlength=7)[1:]
  probability= count / len(throws)
  return probability

theoritical_probability=np.array([1/6]*6)

#Simulate 10,50 and 100 throws
throws_10=throw_die(10)
throws_50=throw_die(50)
throws_100=throw_die(100)

#Calculation of Monte Carlo probabilities for each set
monte_carlo_probability_10=calculate_probability(throws_10)
monte_carlo_probability_50=calculate_probability(throws_50)
monte_carlo_probability_100=calculate_probability(throws_100)

#Print separate results for theoritical and Monte Carlo probabilities for each case
print("Results for 10 throws: ")
print("Theoritical Probailities: ")
print(f"1: {theoritical_probability[0]:.2f},2: {theoritical_probability[1]:.2f},3: {theoritical_probability[2]:.2f},4: {theoritical_probability[3]:.2f},5: {theoritical_probability[4]:.2f},6: {theoritical_probability[5]:.2f}")
print("Monte Carlo Probabilities: ")
print(f"1: {monte_carlo_probability_10[0]:.2f},1: {monte_carlo_probability_10[1]:.2f},3: {monte_carlo_probability_10[2]:.2f},4: {monte_carlo_probability_10[3]:.2f},5: {monte_carlo_probability_10[4]:.2f},6: {monte_carlo_probability_10[5]:.2f}")

print("\nResults for 50 throws: ")
print("Theoritical Probailities: ")
print(f"1: {theoritical_probability[0]:.2f},2: {theoritical_probability[1]:.2f},3: {theoritical_probability[2]:.2f},4: {theoritical_probability[3]:.2f},5: {theoritical_probability[4]:.2f},6: {theoritical_probability[5]:.2f}")
print("Monte Carlo Probabilities: ")
print(f"1: {monte_carlo_probability_50[0]:.2f},2: {monte_carlo_probability_50[1]:.2f},3: {monte_carlo_probability_50[2]:.2f},4: {monte_carlo_probability_50[3]:.2f},5: {monte_carlo_probability_50[4]:.2f},6: {monte_carlo_probability_50[5]:.2f}")

print("\nResults for 100 throws: ")
print("Theoritical Probailities: ")
print(f"1: {theoritical_probability[0]:.2f},2: {theoritical_probability[1]:.2f},3: {theoritical_probability[2]:.2f},4: {theoritical_probability[3]:.2f},5: {theoritical_probability[4]:.2f},6: {theoritical_probability[5]:.2f}")
print("Monte Carlo Probabilities: ")
print(f"1: {monte_carlo_probability_100[0]:.2f},2: {monte_carlo_probability_100[1]:.2f},3: {monte_carlo_probability_100[2]:.2f},4: {monte_carlo_probability_100[3]:.2f},5: {monte_carlo_probability_100[4]:.2f},6: {monte_carlo_probability_100[5]:.2f}")
