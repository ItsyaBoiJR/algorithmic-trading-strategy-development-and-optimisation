# Algorithmic Trading Strategy Development and Optimisation

This repository contains the implementation of the algorithmic trading strategy outlined in the research paper **"Algorithmic Trading Strategy Development and Optimisation"** by Owen Nyo Wei Yuan, Victor Tan Jia Xuan, Ong Jun Yao Fabian, and Ryan Tan Jun Wei. The code integrates multiple technical indicators with sentiment analysis to develop an optimized trading strategy, leveraging historical market data and computational techniques.

## Overview

Algorithmic trading involves using computational models to make trading decisions in financial markets. This research paper proposes an enhanced strategy for algorithmic trading, combining:

1. **Technical Indicators**: Includes moving averages, momentum, and volatility measures.
2. **Sentiment Analysis**: Utilizes **FinBERT**, a pre-trained language model fine-tuned for financial sentiment analysis, to extract market sentiment from earnings call transcripts.
3. **Optimization Techniques**: Improves the trading strategy by tuning parameters to maximize performance metrics such as total return, Sharpe ratio, and minimizing drawdown.

The implementation in this repository replicates the methodology described in the paper and provides tools to test and evaluate the strategy on historical S&P 500 market data.

## Features

1. **Data Preprocessing**:
   - Load and clean historical S&P 500 market data.
   - Preprocess earnings call transcripts for input to the FinBERT sentiment analysis model.

2. **Technical Indicator Calculation**:
   - Compute moving averages, momentum, and volatility indicators for assets in the dataset.

3. **Sentiment Analysis**:
   - Use FinBERT to assess the sentiment of earnings call transcripts (positive, neutral, negative).
   - Integrate sentiment scores into the trading strategy.

4. **Trading Strategy Implementation**:
   - Combine technical indicators and sentiment analysis into a single decision-making framework.
   - Generate buy/sell signals based on the strategy logic.

5. **Backtesting and Evaluation**:
   - Simulate the performance of the trading strategy on historical data.
   - Calculate performance metrics such as total return, Sharpe ratio, and maximum drawdown.

6. **Optimization**:
   - Optimize the weights and parameters of the strategy to improve overall performance.

## Requirements

The implementation is written in Python and leverages the PyTorch library for FinBERT-based sentiment analysis. Additionally, it uses common data science and financial libraries for data manipulation, visualization, and backtesting.

### Dependencies

- Python >= 3.8
- PyTorch >= 1.9.0
- Transformers (Hugging Face library)
- pandas
- numpy
- matplotlib
- scikit-learn
- TA-Lib (for technical indicators)
- backtrader (for backtesting)

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## Repository Structure

```
.
├── data/                         # Scripts and example datasets
├── notebooks/                    # Jupyter notebooks for exploration and visualization
├── src/                          # Source code for the implementation
│   ├── preprocessing.py          # Data loading and preprocessing scripts
│   ├── technical_indicators.py   # Technical indicator calculation
│   ├── sentiment_analysis.py     # FinBERT sentiment analysis integration
│   ├── strategy.py               # Core trading strategy implementation
│   ├── backtester.py             # Backtesting framework
│   └── optimizer.py              # Strategy optimization module
├── tests/                        # Unit tests for the codebase
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

## Usage

1. **Data Preparation**:
   - Place the historical S&P 500 market data in the `data/` directory.
   - If using custom earnings call transcripts, place them in the same folder.

2. **Preprocess Data**:
   Run the preprocessing script to clean and prepare the data:
   ```bash
   python src/preprocessing.py --data_dir data/
   ```

3. **Calculate Technical Indicators**:
   Compute the required technical indicators using:
   ```bash
   python src/technical_indicators.py --input data/processed_data.csv --output data/indicators.csv
   ```

4. **Run Sentiment Analysis**:
   Use FinBERT to perform sentiment analysis on the earnings call transcripts:
   ```bash
   python src/sentiment_analysis.py --transcripts_dir data/transcripts/ --output data/sentiment_scores.csv
   ```

5. **Backtest the Strategy**:
   Backtest the strategy to evaluate its performance:
   ```bash
   python src/backtester.py --data_dir data/ --results_dir results/
   ```

6. **Optimize the Strategy**:
   Run the optimizer to improve strategy parameters:
   ```bash
   python src/optimizer.py --data_dir data/ --results_dir results/
   ```

## Results

The performance of the enhanced trading strategy is evaluated using the following metrics:

- **Total Return**: Measures the overall profitability of the strategy.
- **Sharpe Ratio**: Assesses risk-adjusted return.
- **Maximum Drawdown**: Evaluates the largest peak-to-trough decline.

The paper demonstrates that the optimized strategy significantly outperforms a baseline model in terms of these metrics.

## Key Insights

- **Integration of Sentiment Analysis**: By incorporating FinBERT sentiment analysis, the strategy can account for market sentiment derived from textual data.
- **Technical Indicators as Signals**: Combining multiple technical indicators provides a robust basis for generating trading signals.
- **Optimization for Performance**: Computational optimization techniques enhance the effectiveness of the strategy by fine-tuning its parameters.

## Future Work

1. Extend the strategy to other financial markets and asset classes.
2. Explore alternative sentiment analysis models and datasets.
3. Investigate the impact of additional technical indicators.
4. Incorporate reinforcement learning for adaptive trading strategies.

## Contribution

Contributions to this repository are welcome. Please create an issue or submit a pull request for any enhancements or bug fixes.

### Authors

- Owen Nyo Wei Yuan
- Victor Tan Jia Xuan
- Ong Jun Yao Fabian
- Ryan Tan Jun Wei

### Citation

If you find this repository or the associated research paper useful, please cite:

```
@article{nyo2023algorithmic,
  title={Algorithmic Trading Strategy Development and Optimisation},
  author={Nyo, Owen Wei Yuan and Tan, Victor Jia Xuan and Ong, Jun Yao Fabian and Tan, Ryan Jun Wei},
  journal={arXiv preprint arXiv:2603.15848v2},
  year={2023}
}
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.