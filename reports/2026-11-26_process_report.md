# Forecasting palm oil prices 1 to 13 weeks ahead: what we did and what we learned

*Process report for building the MScAC presentation slides. Not a paper: each section gives the
key message, what we did, the figure to show, and a note for the slide. All numbers are from
weekly backtests on palm oil (USD) as of November 2026.*

---

## 0. The story in one slide

- **Question:** can we forecast where the palm oil price will be in 1 to 13 weeks better than "it
  stays where it is" (a random walk)?
- **What the data says:** the price is very close to a random walk. Its *direction* is almost
  unpredictable, but its *volatility* is predictable.
- **What worked:** a small, constrained regression that uses (1) good volatility modelling and
  (2) information the cash price has not absorbed yet (soybean oil and palm oil futures that
  trade a day later). Final model: about **5.6% better than the random walk at 1 to 2 weeks
  and 3.9% at 4 weeks** (CRPS, 2018 to 2026, every interval above zero). Includes Yahoo
  Finance futures, exploration only. Nothing beats the
  random walk at 8 to 13 weeks.
- **What did not work:** seasonality, monthly averaging, more drivers, fundamentals (stocks,
  El Nino), a time-series foundation model on its own (Chronos-2, TiRex-2), gradient boosting,
  and clever learned combinations (Bayesian Predictive Synthesis).
- **Lesson:** in a near-efficient market the gains are real but small, and they come from
  *uncertainty* and *timing*, not from discovering hidden trends.

---

## 1. Motivation

**Key message:** a buyer of palm oil needs a range for next month's price, not a single number.

- Palm oil is the most used vegetable oil in the world (food, cosmetics, biodiesel). Our
  industry partner buys it, so price moves over the next 1 to 13 weeks matter for purchasing
  decisions.
- A useful forecast is a **distribution**: "the price will most likely change by -2% to +3%,
  with a 10% chance of a fall below -6%". So every model outputs 99 quantiles of the h-week
  change, not a point.
- The benchmark that is hard to beat in commodity markets is the **random walk**: tomorrow's
  best guess is today's price, with a spread taken from past price changes. Every result below
  is "how much better than the random walk".
- The project design had two candidate routes for using outside information ("drivers"):
  - **Path A:** feed drivers directly into a time-series foundation model (Chronos-2, a
    pretrained transformer that forecasts any series zero-shot).
  - **Path B:** build a separate driver model and combine it with the foundation model
    (Bayesian Predictive Synthesis, BPS, or a simple pool).

*Slide note:* one slide. A picture of a price fan chart (Figure 9) explains "distribution, not
point" faster than words.

---

## 2. Data collection

**Key message:** everything is aligned to "what was actually known on the Friday we forecast".

| Group | Series | Source |
|---|---|---|
| Target | Palm oil, crude, Malaysia, daily, converted to USD | MPOB daily CPO price (local delivered), Bank Negara same-day USD/MYR rate |
| Sister oil | US soybean oil, cash price | USDA AMS Iowa crude soybean oil (via CARD, Iowa State) |
| Energy | Brent, NY Harbor and Gulf diesel, natural gas, palm-oil/gasoil spread (POGO) | FRED / EIA (first-release values from ALFRED) |
| FX | USD/MYR, BRL, CNY, CAD, INR, broad dollar index | Bank Negara, FRED H.10 |
| Crops | soybeans, corn, wheat cash prices | USDA Grain Transportation Report, CARD |
| Supply and weather | MPOB exports, stocks and production; Nino 3.4; palm-belt rainfall; ocean freight index | MPOB, NOAA, NASA POWER, BLS |
| Market timing | CME palm oil futures (USD, settles on Bursa Malaysia FCPO), daily | Yahoo Finance (internal exploration only, see caveats) |

How the data was made safe to backtest:

- **Weekly grid:** a forecast is made every Friday. Each series enters with its **release date**,
  not its observation date (for example, Thursday's MPOB price is published on Friday; monthly
  MPOB stocks on the 15th of the next month; FRED series use the first-published value, not the
  revised one).
- **Leakage test:** the project has a test that changes all data after a cut-off and checks that
  every earlier forecast stays bit-identical.
- **History:** weekly prices from January 2008 to October 2026 (983 weeks).

*Slide note:* a table of driver families plus one sentence on "point-in-time" data. The audience
will ask "how do you avoid look-ahead?": answer with release dates and the leakage test.

---

## 3. Evaluation setup (needed to read every later number)

**Key message:** we test the way the model would have been used, one Friday at a time.

- **Rolling origin:** at each Friday from 2016 the model sees only data released by that Friday,
  forecasts 1, 2, 4, 8 and 13 weeks ahead, and is refitted as new outcomes arrive. Scoring starts
  in December 2017 (two years of warm-up).
- **Split:** *validation* = forecasts made 2018 to 2020; *test* = 2021 to 2026. Main tables also
  show the whole period 2018 to 2026.
- **Score: CRPS** (continuous ranked probability score). Think of it as "mean absolute error for a
  whole distribution": it rewards a forecast that is both centred well and as narrow as it can
  honestly be. Lower is better. We report the **% CRPS gain over the random walk**.
- **Uncertainty:** a 95% interval from a moving-block bootstrap (blocks of 13+ weeks, because
  forecasts on neighbouring weeks are correlated). "Significant" here means the interval is
  above zero.
- **Calibration check:** how often the true value falls inside the 90% band (should be about 0.90).

*Slide note:* one diagram of rolling origins (a timeline with a moving "today" line) plus one
sentence on CRPS. Avoid formulas.

---

## 4. Exploratory analysis: what the data told us, and why it led to our methods

### 4.1 Changes are mostly noise, but volatility clusters

![Weekly changes and volatility](figures/process_report/fig1_changes_and_volatility.png)

- Weekly changes are usually within +-5%, but calm years (annualised volatility around 15%) are
  interrupted by shocks: the 2008 financial crisis, COVID in 2020, and 2022 (war in Ukraine,
  Indonesia's export ban), when volatility reached 60 to 80%.
- **Implication:** the width of the forecast must change over time. A fixed spread (the plain
  random walk) is too wide in calm years and too narrow in shocks.

### 4.2 Direction has almost no memory; size has a lot

![Autocorrelation of changes and squared changes](figures/process_report/fig2_acf_returns_vs_squared.png)

- Left: this week's change says very little about next week's (autocorrelation 0.12 at lag 1,
  around zero after 4 weeks). There is a weak short-term momentum, nothing more.
- Right: the *size* of changes (squared changes) is strongly persistent (0.2 to 0.3 for several
  weeks, positive for months).
- **Implication:** this is the classic signature of a financial price. It points directly to
  **volatility models (EWMA, GARCH)** for the spread and only a **small, shrunk momentum term**
  for the centre.

### 4.3 "I can see seasonality": not stable enough to forecast with

![Month-of-year pattern in two periods](figures/process_report/fig3_seasonality_not_stable.png)

- Palm oil has a production cycle, and the price chart looks seasonal. But the average 4-week
  change by calendar month in 2008 to 2015 and in 2016 to 2026 only partly agree (correlation
  0.35; July, August and October flip sign).
- A seasonal-mean model did not beat the random walk out of sample (test gain +1.2 / +1.0 /
  +0.6% at 1 / 2 / 4 weeks, all intervals include zero).

![Overlapping 4-week changes look wavy even for a random walk](figures/process_report/fig4_waves_from_overlap.png)

- Why do charts *look* seasonal? Plotting the 4-week change at every week overlaps the windows,
  which produces smooth waves even for a pure random walk (bottom panel: palm's own weekly
  changes in random order). The eye sees cycles that are not there.
- **Implication:** no seasonal component in the final model. Monthly aggregation was also tried
  and did not help.

### 4.4 Drivers move *with* palm oil, not *before* it

![Lead-lag correlations](figures/process_report/fig5_lead_lag.png)

- Soybean oil and palm oil futures are strongly correlated with palm oil in the **same week**
  (0.47 and 0.56). One week earlier, soybean oil's correlation drops to 0.06.
- The only lead left is small and comes from **timing**: the US soybean market and the futures
  market close after the Malaysian cash price is recorded, so on Friday they contain news the
  cash price has not shown yet (Figure 6). The futures' "1 week before" bar (0.30) is mostly this
  one-day overlap.
- A long-run equilibrium between palm and soybean oil (cointegration) was not stable: the fitted
  ratio drifted from 0.93 to 0.75 over the sample, so an error-correction model did not help.
- **Implication:** a driver helps only if it is released *before* the target price reflects the
  same news. That decided the driver story in Section 6.

![Timing of cash price and futures on a forecast Friday](figures/process_report/fig6_timing.png)

*Slide note:* Figures 2, 4 and 6 are the three most useful EDA slides. Figure 4 is a good
"audience participation" moment: ask which panel is real.

---

## 5. Methods

**Key message:** we tried the project design first, then simpler and simpler models, because the
data rewarded simplicity.

### 5.1 The project design (M0 to M5)

| Model | What it is |
|---|---|
| M0 | Random walk: no change, spread from past h-week changes |
| M1 | Chronos-2 zero-shot on palm's own history |
| M2 | Chronos-2 with drivers as past covariates (Path A) |
| M3 | Driver regression (Path B ingredient) |
| M4 | Bayesian Predictive Synthesis of M1 and M3 (Path B) |
| M5 | Linear pool of M1 and M3 (Path B) |

### 5.2 What we added along the way

- **Volatility models for the spread:** EWMA on daily prices, HAR, and **GARCH(1,1) on daily
  returns**. GARCH lets volatility jump in a shock and then decay back to normal, which suits
  2 to 4 week horizons.
- **Constrained regression for the centre** (our final M3): a regression of the next h-week
  change (scaled by volatility) on a few inputs whose sign we fix in advance from economics:
  palm's 1- and 4-week momentum, soybean oil's change this week and last week, and (final
  version) palm futures' change this week, last week, and from Thursday to Friday. Three safety
  rails keep it from overfitting:
  1. a coefficient with the wrong sign is dropped;
  2. the fitted move is halved (shrinkage toward "no change");
  3. the move is capped at half a standard deviation.
  The forecast distribution is the GARCH spread shifted by this small centre.
- **Combinations:** equal averaging of quantiles, a linear pool, BPS, learned weights, and online
  "pick the recent best model".
- **Other model families**, to make sure we were not missing something: ARMA, exponential
  smoothing, Theta, Holt damped trend, a second foundation model (TiRex-2), and LightGBM quantile
  regression on volatility and momentum features.

*Slide note:* show the constrained regression as a picture: "GARCH gives the width, the
regression nudges the middle a little, with three guard rails".

---

## 6. Driver selection: why we ended with so few drivers

**Key message:** many drivers looked good on validation and then failed on the test years. We
retreated to the drivers that have a timing reason to work.

1. **Team screen:** about 25 candidate drivers across energy, FX, crops, supply and weather were
   screened with Granger tests and cross-correlations. Most of their correlation with palm is
   same-week; by the time a driver is released, the palm price has already moved.
2. **Chronos-2 + each driver (Path A), one at a time:** on validation almost every driver
   "helped" (Chronos-2 + soy + POGO: +7% at 2 to 4 weeks). On test none of them did, and
   Chronos-2 with *all* drivers together was worse than the random walk (-2.8% at 1 week).
3. **Driver regression chosen on validation:** the best validation model (mean gain +8%) fell to
   -8.5% at 8 weeks on test. This is the **winner's curse**: picking the best of many noisy
   candidates on one period selects luck.
4. **Fundamentals:** MPOB stocks, production and El Nino did not pass a pre-registered screen
   on 2008 to 2015 data (only stocks at 4 weeks, weakly). They also come with a one-month
   release delay.
5. **What survived:** soybean oil (its edge is roughly one day of timing) and, in the final
   step, **palm oil futures**, for the same timing reason (Figure 6). Adding futures lifted the
   constrained regression from +2.7 / +3.3 / +2.4% to +5.6 / +5.6 / +3.9% over the random walk at
   1 / 2 / 4 weeks (2018 to 2026). In the pre-registered check (futures added to the
   equal-average model) the improvement was +1.2 / +0.9 / +0.6 points with every interval above
   zero. As a **negative control** we shifted the futures by two years: the improvement
   disappeared (-0.1 points). So the gain comes from the futures' information, not from the extra
   flexibility.

**Path A vs Path B (the project's main question), with soybean oil as the only driver:**
Path B with a linear pool was 1 to 2 points ahead of Path A at 1 to 4 weeks, but not
significantly. BPS was *worse* than a simple average at 2 to 13 weeks. The quality of the driver
model mattered much more than the combination method.

*Slide note:* a "funnel" slide (25 candidates, then validation winners, then test survivors:
soybean oil and futures) and one sentence on the winner's curse. This is the most important
lesson for an ML audience.

---

## 7. Results

### 7.1 The model ladder

![CRPS gain over the random walk, 2018-2026](figures/process_report/fig7_model_ladder.png)

*Includes Yahoo Finance futures, exploration only.*

CRPS gain over the random walk (%), 1 / 2 / 4 weeks; **bold** = 95% interval above zero.

| Model | 2018-2026 | Test 2021-2026 | Validation 2018-2020 |
|---|---|---|---|
| Chronos-2 (M1) | -0.6 / +1.6 / +1.5 | -1.8 / -0.1 / -0.1 | +1.8 / **+5.0** / +4.4 |
| Chronos-2 + soybean oil (M2, Path A) | +0.4 / **+2.3** / +2.3 | -0.4 / +0.5 / +0.4 | +2.0 / **+6.0 / +5.7** |
| BPS of M1 and the regression (M4, Path B) | **+1.7** / +1.5 / 0.0 | +1.3 / +0.7 / -1.2 | **+2.5** / +3.0 / +2.2 |
| GARCH volatility only | **+2.0 / +1.9** / +1.4 | **+2.0 / +2.3 / +2.3** | +1.8 / +0.9 / -0.2 |
| Constrained regression, soybean oil | **+2.7 / +3.3 / +2.4** | **+2.5 / +3.3 / +2.9** | **+3.1 / +3.4** / +1.4 |
| Equal average of GARCH, regression, M2 | **+2.7 / +3.2 / +2.5** | **+2.1 / +2.7 / +2.4** | **+3.7 / +4.3 / +2.8** |
| **Final: constrained regression + futures** | **+5.6 / +5.6 / +3.9** | **+4.7 / +5.4 / +4.7** | **+7.5 / +6.2** / +2.3 |

At 8 and 13 weeks no model has an interval above zero (final model: +0.5 / +0.2% over
2018 to 2026). For those horizons the honest recommendation is the random walk.

How to read it:

- Each step to the right is simpler *or* better informed, never more flexible.
- Most of the gain over the random walk comes from two places: **the spread** (GARCH alone gives
  about 2%) and **timing information** (futures add about 2 to 3 points at 1 to 2 weeks).
- Calibration: the final model's 90% band covers 90% of outcomes at 1 to 2 weeks but only 85% at
  4 weeks (slightly too narrow).

### 7.2 When the gains happen

![Cumulative gain over the random walk](figures/process_report/fig8_cumulative_gain.png)

*Includes Yahoo Finance futures, exploration only.*

- Chronos-2 (orange) wins in trending years (2019 to 2020, 2024 to 2026) and gives it all back in
  the 2021 to 2023 shocks, when trends reversed. It behaves like a trend follower. This explains
  why it looked strong on validation and weak on test.
- The final model (blue) gains steadily, with jumps during shocks: when the market moves fast,
  knowing Friday's futures price is worth the most.

### 7.3 What a forecast looks like

![1-week fan chart](figures/process_report/fig9_fan_chart_1w.png)

*Includes Yahoo Finance futures, exploration only.*

- The median (blue line) leans a little in the right direction; the real value is the band. It
  widens when the market is nervous and narrows when it is calm, while the random walk's band
  (grey) stays fixed.

*Slide note:* Figure 7 is the main result slide; Figure 8 is the "why validation and test
disagreed" slide.

---

## 8. Conclusion

1. **The gain is real but limited.** About 5 to 6% better than a random walk at 1 to 2 weeks and
   about 4% at 4 weeks, consistent across validation and test. Nothing works at 8 to 13 weeks.
2. **The price is close to a random walk, and that is expected.** Palm oil is a traded commodity.
   Public information is priced in within days, so the direction of future moves is close to
   unpredictable. What *is* predictable is how uncertain the next weeks will be.
3. **Drivers matter only through timing.** Fundamentals and macro drivers are correlated with
   palm oil but arrive too late to forecast it. Soybean oil and futures help because they carry
   the same news a day earlier than the cash price we forecast.
4. **Simple beats clever.** Equal averaging beat learned weights and BPS. A small regression with
   sign constraints and shrinkage beat gradient boosting. A foundation model alone did not beat
   the random walk reliably.
5. **Validation can lie.** With 150 to 300 weekly forecasts per period and overlapping targets,
   picking the best of many models on validation mostly selects luck. Pre-registering the
   rules, using placebo tests, and reporting intervals were what kept the conclusions honest.

### Limitations and next steps

- **Futures data:** the futures come from Yahoo Finance, whose terms forbid automated download.
  They were used for internal exploration only. A presentation or deliverable should either use
  a licensed source (for example Bursa Malaysia FCPO via the partner's data provider) or present
  the futures result as exploratory.
- **The test period was looked at many times** during the project. The final model (regression
  + futures) was picked after seeing these results, from three futures variants; the futures
  effect itself passed a pre-registered test and a placebo, but the exact final configuration
  should be confirmed on new data.
- **Bands at 4+ weeks are slightly too narrow** (85% coverage for a 90% band): a simple width
  calibration is the next improvement.
- **Data permissions:** MPOB stocks and production data are not used in the final model; their
  academic use was not confirmed.

---

## Appendix A. Everything we tried (for the Q&A slide)

| Idea | Outcome |
|---|---|
| Seasonality (month-of-year mean) | Not stable across periods; no out-of-sample gain |
| Monthly aggregation | Did not help |
| ARMA, exponential smoothing, Theta, Holt damped trend | About equal to the random walk; Holt was best on validation and worst on test |
| EWMA / HAR / GARCH volatility | GARCH best: about +2% everywhere; the main "free" gain |
| Chronos-2 zero-shot | Strong in trending years, weak in 2021 to 2023; not reliable alone |
| TiRex-2 (second foundation model) | More stable than Chronos-2 alone, but no gain inside the combination |
| LightGBM quantile regression | Overfitted (too narrow); worse than the volatility models |
| Event or regime switching | No reliable gain; shocks cannot be predicted in advance |
| Fundamentals (stocks, production, El Nino) | Failed the pre-registered screen |
| Many drivers into Chronos-2 | Validation gains, test losses (winner's curse) |
| BPS, learned weights, online model selection | All worse than an equal average |
| Soybean oil in a constrained regression | Kept: about +3% |
| Palm oil futures (timing) | Kept: a further +1 to +3 points at 1 to 2 weeks; placebo passes |

## Appendix B. Suggested slide order (about 12 slides)

1. Title and question
2. Why a distribution, and the random-walk benchmark (Figure 9)
3. Data and point-in-time alignment (table)
4. Evaluation: rolling origin and CRPS (timeline diagram)
5. EDA 1: volatility clusters (Figures 1 and 2)
6. EDA 2: seasonality is an illusion (Figures 3 and 4)
7. EDA 3: drivers move with palm oil, not before it (Figures 5 and 6)
8. Methods: project design, then what we added
9. Driver selection funnel and the winner's curse
10. Main result: the model ladder (Figure 7)
11. Why validation and test disagreed (Figure 8)
12. Conclusion and limitations
