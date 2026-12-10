# Black-Scholes Option Pricing

An implementation of the Black-Scholes model for European call and put options.

## Parameters

- Stock price: $137.50
- Strike price: $145.00
- Risk-free rate: 4.25%
- Annual volatility: 23.8%
- Time to maturity: 1.5 years

## Results

- Call option price: $16.59
- Put option price: $15.13

![Option Prices](option_prices.png)

See summary.txt for numerical results.

## Usage

    pip install -r requirements.txt
    python black_scholes.py

## Limitations

- European options only.
- Constant volatility and risk-free rate.
- No dividends.
- All parameters are hypothetical.