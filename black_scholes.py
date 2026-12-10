import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

S = 137.50
K = 145
r = 0.0425
sigma = 0.238
T = 1.5

d1 = (np.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
d2 = d1 - sigma * np.sqrt(T)

call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
put = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

summary = f"""Black-Scholes Option Pricing
Stock price: ${S:.2f}
Strike price: ${K:.2f}
Risk-free rate: {r * 100:.2f}%
Volatility: {sigma * 100:.2f}%
Time to maturity: {T} years
Call price: ${call:.2f}
Put price: ${put:.2f}
"""

print(summary)

with open("summary.txt", "w") as file:
    file.write(summary)

prices = np.linspace(90, 190, 100)

d1 = (np.log(prices / K) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
d2 = d1 - sigma * np.sqrt(T)

calls = prices * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
puts = K * np.exp(-r * T) * norm.cdf(-d2) - prices * norm.cdf(-d1)

plt.plot(prices, calls, label="Call")
plt.plot(prices, puts, label="Put")
plt.xlabel("Stock Price ($)")
plt.ylabel("Option Price ($)")
plt.title("Black-Scholes Option Pricing")
plt.legend()
plt.savefig("option_prices.png", dpi=300)
plt.close()