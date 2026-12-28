# Accessibility report: Youth Unemployment Across Europe (2016–2025)

Cheena Ayaz · Exercise: Accessibility check

**Tool.** A Python script (`accessibility_check.py`) using the WCAG contrast formula. Ratios are not rounded up to pass. Line and bar colours were sampled from the chart images; Power BI text colour is the theme's nominal value, not sampled. Colour blindness was simulated with the Machado et al. (2009) matrices at full severity. Thresholds: 4.5:1 for text, 3:1 for the parts needed to understand the chart. Gridlines are decorative.

**All values are unweighted country averages from Eurostat.**

## Chart 1. Youth unemployment declined across Europe

### The chart

![Line chart of average youth unemployment, 2016–2025, falling from 21.6% to 16.7% with a rise in 2020.](charts/before/chart1.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Line | #118DFF on #FFFFFF | 3.35:1 | 3:1 | passes |
| Labels and titles (nominal Power BI text colour) | #605E5C on #FFFFFF | 6.46:1 | 4.5:1 | passes |

### Colour-blind safety

One series, so colour carries no information. No red/green.

### Alternative text

**Short:** Line chart of average youth unemployment, 2016–2025, falling from 21.6% to 16.7% with a rise in 2020.

**Long description:** The average was 21.6% in 2016, 19.5% in 2017, 17.5% in 2018 and 16.5% in 2019. It rose to 19.3% in 2020, then was 18.4% in 2021, 16.3% in 2022, 16.2% in 2023, 16.5% in 2024 and 16.7% in 2025.

### What I changed, or why not

Colours not changed: they pass. The y-axis does not start at zero and the smoothed line suggests values between years; in Power BI use a straight line, turn on data labels and title the axis “Unemployment rate (%)”.

## Chart 2. Italy and the country average

### The chart

![Line chart, 2016–2025: Italy’s youth unemployment stays above the country average, but the gap narrows from 16.1 to 3.9 points.](charts/before/chart2.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Italy line | #118DFF on #FFFFFF | 3.35:1 | 3:1 | passes |
| Average line | #12239E on #FFFFFF | 11.93:1 | 3:1 | passes |
| Italy line against average line | #118DFF on #12239E | 3.57:1 | 3:1 | passes |
| Labels and titles (nominal Power BI text colour) | #605E5C on #FFFFFF | 6.46:1 | 4.5:1 | passes |

### Colour-blind safety

The two blues differ mainly in lightness and stay distinguishable in the simulations (2.98:1 to 3.53:1 against each other). The lines are still identified only by the colour of the legend.

### Alternative text

**Short:** Line chart, 2016–2025: Italy’s youth unemployment stays above the country average, but the gap narrows from 16.1 to 3.9 points.

**Long description:** Italy (and average), in %: 2016 37.7 (21.6); 2017 34.6 (19.5); 2018 32.2 (17.5); 2019 29.2 (16.5); 2020 29.8 (19.3); 2021 29.7 (18.4); 2022 23.7 (16.3); 2023 22.7 (16.2); 2024 20.3 (16.5); 2025 20.6 (16.7).

### What I changed, or why not

**To apply in Power BI:** make the average line dashed, add a series label at the end of each line (“Italy”, “Country average”) and use straight lines.

## Chart 3. Ten highest ten-year averages

### The chart

![Bar chart of the ten highest average youth unemployment rates, 2016–2025; North Macedonia is highest at 36.8%.](charts/before/chart3.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Bars | #118DFF on #FFFFFF | 3.35:1 | 3:1 | passes |
| Labels and titles (nominal Power BI text colour) | #605E5C on #FFFFFF | 6.46:1 | 4.5:1 | passes |

### Colour-blind safety

One colour; each bar is named on the axis, so colour is not needed. No red/green.

### Alternative text

**Short:** Bar chart of the ten highest average youth unemployment rates, 2016–2025; North Macedonia is highest at 36.8%.

**Long description:** North Macedonia 36.8%, Greece 34.5%, Spain 33.3%, Italy 28.0%, Serbia 27.8%, Romania 22.8%, Portugal 21.7%, Croatia 21.2%, Sweden 21.2%, France 20.6%. Only the 33 countries with ten years of data are ranked.

### What I changed, or why not

Colours not changed: they pass. **To apply in Power BI:** turn on data labels (one decimal, %), title the value axis, and enlarge the category labels for the PDF.

## Chart 4. Ten lowest ten-year averages

### The chart

![Bar chart of the ten lowest average youth unemployment rates, 2016–2025; Germany is lowest at 6.8%.](charts/before/chart4.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Bars | #118DFF on #FFFFFF | 3.35:1 | 3:1 | passes |
| Labels and titles (nominal Power BI text colour) | #605E5C on #FFFFFF | 6.46:1 | 4.5:1 | passes |

### Colour-blind safety

One colour; each bar is named on the axis, so colour is not needed. No red/green.

### Alternative text

**Short:** Bar chart of the ten lowest average youth unemployment rates, 2016–2025; Germany is lowest at 6.8%.

**Long description:** Germany 6.8%, Switzerland 8.1%, Czechia 8.2%, Iceland 8.7%, Netherlands 9.3%, Malta 9.9%, Austria 10.6%, Slovenia 11.4%, Denmark 11.8%, Norway 12.2%. Only the 33 countries with ten years of data are ranked.

### What I changed, or why not

Colours not changed: they pass. **To apply in Power BI:** turn on data labels (one decimal, %), title the value axis, and enlarge the category labels for the PDF. Charts 3 and 4 use different axis ranges, so bar lengths must not be compared between them.

## Chart 5. Map of average youth unemployment

### The chart

![Map of Europe highlighting the countries in the data; all have the same blue, so rates cannot be read from the map.](charts/before/chart5.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Country fill against sea | #6AB4F7 on #ACC7F2 | 1.29:1 | 3:1 | **does not pass** |
| Country fill against other land | #6AB4F7 on #EFEEEA | 1.91:1 | 3:1 | **does not pass** |

### Colour-blind safety

Every country in the data has the same blue, so the map does **not** show how rates differ, even for readers with full colour vision. It only shows which countries are included.

### Alternative text

**Short:** Map of Europe highlighting the countries in the data; all have the same blue, so rates cannot be read from the map.

**Long description:** Countries covered by the dataset are shaded in one blue. Ten-year averages range from 6.8% in Germany to 36.8% in North Macedonia; see charts 3 and 4 for values.

### What I changed, or why not

**To apply in Power BI:** Format visual → Fill colors → fx → Gradient on average unemployment_rate, from #FEE5D9 to #A50F15, add country borders (#333333) and a legend with values. Exclude or mark Bosnia and Herzegovina and Montenegro (five years only). After this, update the alternative text to say that darker means higher.

## Chart 6. Average youth unemployment by gender

### The chart

![Bar chart of average youth unemployment by gender, 2016–2025: females 18.16%, males 17.76%.](charts/before/chart6.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Bars | #3274A1 on #FFFFFF | 5.06:1 | 3:1 | passes |
| Error bars on bars | #424242 on #3274A1 | 1.99:1 | 3:1 | **does not pass** |
| Text | #000000 on #FFFFFF | 21.00:1 | 4.5:1 | passes |

### Colour-blind safety

Bars are named on the axis, so colour is not needed.

### Alternative text

**Short:** Bar chart of average youth unemployment by gender, 2016–2025: females 18.16%, males 17.76%.

**Long description:** The female average is 0.4 points above the male average. The 95% confidence intervals overlap widely, so the chart does not show a clear difference.

### What I changed, or why not

The error bars did not pass. I changed the bars to #0072B2 and the error bars to black (4.05:1), added value labels and explained the error bars.

![Bar chart of average youth unemployment by gender, 2016–2025: females 18.16%, males 17.76%.](charts/after/chart6.png)

## Chart 7. Youth unemployment by gender over time

### The chart

![Line chart of youth unemployment by gender, 2016–2025: females are above males in nine of ten years, by at most 1.3 points.](charts/before/chart7.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| Females line | #1F77B4 on #FFFFFF | 4.82:1 | 3:1 | passes |
| Males line | #FF7F0E on #FFFFFF | 2.53:1 | 3:1 | **does not pass** |
| Text | #000000 on #FFFFFF | 21.00:1 | 4.5:1 | passes |

### Colour-blind safety

Both series used circles and solid lines: only colour told them apart. No red/green.

### Alternative text

**Short:** Line chart of youth unemployment by gender, 2016–2025: females are above males in nine of ten years, by at most 1.3 points.

**Long description:** Females and males, in %: 2016 21.65 and 21.64; 2017 19.66 and 19.43; 2018 17.35 and 17.67; 2019 16.73 and 16.56; 2020 19.74 and 19.09; 2021 19.29 and 17.95; 2022 17.05 and 15.95; 2023 16.44 and 16.32; 2024 16.70 and 16.39; 2025 16.96 and 16.58.

### What I changed, or why not

The orange line did not pass. New colours: females #0072B2 (5.19:1), males #D55E00 (3.87:1). I added squares and a dashed line for males, and labels at the line ends.

![Line chart of youth unemployment by gender, 2016–2025: females are above males in nine of ten years, by at most 1.3 points.](charts/after/chart7.png)

## Chart 8. Youth unemployment by education level

### The chart

![Line chart of youth unemployment by education, 2016–2025: the lowest level (ISCED 0–2) is far above upper secondary and tertiary every year.](charts/before/chart8.png)

### Contrast

| Pair | Colours | Ratio | Needed | Result |
|---|---|---|---|---|
| All levels | #1F77B4 on #FFFFFF | 4.82:1 | 3:1 | passes |
| ISCED 0–2 | #FF7F0E on #FFFFFF | 2.53:1 | 3:1 | **does not pass** |
| ISCED 5–8 | #2CA02C on #FFFFFF | 3.40:1 | 3:1 | passes |
| ISCED 3–4 | #D62728 on #FFFFFF | 5.02:1 | 3:1 | passes |
| Text | #000000 on #FFFFFF | 21.00:1 | 4.5:1 | passes |

### Colour-blind safety

The chart used red against green, and identical markers and line styles: colour was the only way to tell the four lines apart.

### Alternative text

**Short:** Line chart of youth unemployment by education, 2016–2025: the lowest level (ISCED 0–2) is far above upper secondary and tertiary every year.

**Long description:** ISCED 0–2 goes from 28.7% (2016) to 25.6% (2025); ISCED 3–4 from 19.1% to 14.0%; ISCED 5–8 from 19.5% to 15.0%; all levels from 20.8% to 16.3%. All rise in 2020. ISCED 3–4 and 5–8 stay close, never more than 1.7 points apart.

### What I changed, or why not

I removed the red/green pair, gave each line its own marker and line style, added direct labels and used a wide chart. ISCED 0–2 #D55E00, 3–4 #0072B2, 5–8 #AA4499 (5.26:1), all levels #595959 (7.00:1). The new colours can still look similar in the simulations, so markers, line styles and labels are what separate the lines.

![Line chart of youth unemployment by education, 2016–2025: the lowest level (ISCED 0–2) is far above upper secondary and tertiary every year.](charts/after/chart8.png)

## Use of AI

Claude (Anthropic) checked the charts, wrote the script, drafted the alternative texts and made the fixed charts 6–8. My own verification: [write what you checked, e.g. two ratios in the WebAIM Contrast Checker and the alternative-text numbers against the CSV files].
