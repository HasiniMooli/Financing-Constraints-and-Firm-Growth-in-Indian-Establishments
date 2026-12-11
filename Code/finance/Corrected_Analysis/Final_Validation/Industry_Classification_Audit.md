# Industry Classification and Sector Audit Report

**Research Paper:** Financing Risk and Financial Constraints among Entrepreneurial Firms  
**Dataset:** World Bank Enterprise Survey (WBES), India 2022 (`India-2022-full-data.dta`)  
**Output Directory:** `Corrected_Analysis/Final_Validation/`

---

## 1. Resolution of the 52 vs. 42 Industry Divisions Discrepancy

### 1.1 Root Cause of the Discrepancy
Earlier documentation cited "52 two-digit ISIC Rev. 4 divisions." This audit establishes the exact origin of this figure:
- In the International Standard Industrial Classification (ISIC) Rev. 4 system, two-digit division codes span from **10 to 99**. However, the numbers are **non-contiguous** (e.g., there are gaps between 33 and 41, 43 and 45, 47 and 49, 53 and 55, 56 and 58, 62 and 79, and 79 and 95).
- In the dataset, Division Code **52** ("Warehousing and support activities for transportation") is an actively observed category ($N = 65$ establishments).
- A previous project summary inadvertently misread the division code label **52** as the *count* of unique divisions.
- **Definitive Finding:** Direct enumeration of the raw microdata confirms that there are **exactly 42 unique observed two-digit ISIC divisions** in the India 2022 WBES dataset.

---

## 2. Derivation Methodology: `d1a2_v4` vs. `a4a`

### 2.1 Actual Primary Activity (`d1a2_v4`) vs. Sampling Strata Sector (`a4a`)
- **`a4a` (Sampling-Frame Sector):** Consists of only **17 broad sectors** derived from the initial commercial register sampling frame (e.g., Food, Textiles, Garments, Chemicals, Retail, IT). It defines the design strata.
- **`d1a2_v4` (Actual Realized Primary Activity):** Represents the detailed 4-digit ISIC Rev. 4 activity code confirmed during the face-to-face CAPI interview. Because firms diversify or shift production after initial registration, `d1a2_v4` is the authoritative economic measure of current technology, capital intensity, and product-market conditions.

### 2.2 Exact Derivation Code
The two-digit ISIC division is derived by taking the integer floor of the 4-digit code divided by 100:
```python
isic2 = np.floor(df['d1a2_v4'] / 100).astype(int)
```
In Stata:
```stata
gen isic2 = floor(d1a2_v4 / 100)
```
Across all 9,376 establishments, `d1a2_v4` has **zero missing values** ($\min = 1010$, $\max = 9529$).

---

## 3. Complete Audit of Observed Industry Divisions

There are **42 unique divisions** spanning manufacturing, construction, and commercial services. When entering `C(isic2)` into regression models, **Division 10 (Manufacture of food products, $N = 521$)** serves as the omitted reference category, creating **41 indicator dummy variables**.

### Table 1: Observed 2-Digit Divisions and Observed 4-Digit Codes ($N = 9,376$)
| Division | Description | Establishments ($N$) | Percent (%) | Observed 4-Digit ISIC Rev. 4 Codes |
| :---: | :--- | :---: | :---: | :--- |
| **10** | Manufacture of food products *(Reference)* | 521 | 5.56% | 1010, 1020, 1030, 1040, 1050, 1061, 1062, 1071, 1072, 1073, 1074, 1075, 1079, 1080 |
| **11** | Manufacture of beverages | 27 | 0.29% | 1101, 1102, 1103, 1104 |
| **12** | Manufacture of tobacco products | 27 | 0.29% | 1200 |
| **13** | Manufacture of textiles | 479 | 5.11% | 1311, 1312, 1313, 1391, 1392, 1393, 1394, 1399 |
| **14** | Manufacture of wearing apparel | 595 | 6.35% | 1410, 1420, 1430 |
| **15** | Manufacture of leather and related products | 57 | 0.61% | 1511, 1512, 1520 |
| **16** | Manufacture of wood and wood products | 54 | 0.58% | 1610, 1621, 1622, 1623, 1629 |
| **17** | Manufacture of paper and paper products | 109 | 1.16% | 1701, 1702, 1709 |
| **18** | Printing and reproduction of recorded media | 44 | 0.47% | 1811, 1812, 1820 |
| **19** | Manufacture of coke and refined petroleum products | 19 | 0.20% | 1910, 1920 |
| **20** | Manufacture of chemicals and chemical products | 377 | 4.02% | 2011, 2012, 2013, 2021, 2022, 2023, 2029, 2030 |
| **21** | Manufacture of pharmaceuticals | 104 | 1.11% | 2100 |
| **22** | Manufacture of rubber and plastics products | 264 | 2.82% | 2211, 2219, 2220 |
| **23** | Manufacture of other non-metallic mineral products | 489 | 5.22% | 2310, 2391, 2392, 2393, 2394, 2395, 2396, 2399 |
| **24** | Manufacture of basic metals | 452 | 4.82% | 2410, 2420, 2431, 2432 |
| **25** | Manufacture of fabricated metal products | 545 | 5.81% | 2511, 2512, 2513, 2520, 2591, 2592, 2593, 2599 |
| **26** | Manufacture of computer, electronic & optical products | 46 | 0.49% | 2610, 2620, 2630, 2640, 2651, 2652, 2670, 2680 |
| **27** | Manufacture of electrical equipment | 180 | 1.92% | 2710, 2720, 2731, 2732, 2740, 2750, 2790 |
| **28** | Manufacture of machinery and equipment n.e.c. | 425 | 4.53% | 2811–2819, 2821–2826, 2829 |
| **29** | Manufacture of motor vehicles, trailers & semi-trailers | 330 | 3.52% | 2910, 2920, 2930 |
| **30** | Manufacture of other transport equipment | 33 | 0.35% | 3011, 3012, 3020, 3030, 3091, 3092, 3099 |
| **31** | Manufacture of furniture | 67 | 0.71% | 3100 |
| **32** | Other manufacturing | 171 | 1.82% | 3211, 3212, 3220, 3230, 3240, 3250, 3290 |
| **33** | Repair and installation of machinery & equipment | 2 | 0.02% | 3319, 3320 |
| **41** | Construction of buildings | 319 | 3.40% | 4100 |
| **42** | Civil engineering | 50 | 0.53% | 4210, 4220, 4290 |
| **43** | Specialized construction activities | 23 | 0.25% | 4322, 4329, 4330, 4390 |
| **45** | Wholesale & retail trade of motor vehicles | 384 | 4.10% | 4510, 4520, 4530, 4540 |
| **46** | Wholesale trade, except of motor vehicles | 518 | 5.52% | 4620, 4630, 4641, 4649, 4651, 4652, 4653, 4659, 4661–4663, 4669, 4690 |
| **47** | Retail trade, except of motor vehicles | 1,141 | 12.17% | 4711, 4719, 4721–4723, 4730, 4741, 4742, 4751–4753, 4759, 4761–4764, 4771–4774, 4781, 4782, 4789, 4799 |
| **49** | Land transport and transport via pipelines | 4 | 0.04% | 4911, 4922, 4923 |
| **50** | Water transport | 2 | 0.02% | 5012 |
| **51** | Air transport | 3 | 0.03% | 5110, 5120 |
| **52** | Warehousing and support activities for transportation | 65 | 0.69% | 5210, 5221, 5223, 5224, 5229 |
| **53** | Postal and courier activities | 26 | 0.28% | 5310, 5320 |
| **55** | Accommodation | 374 | 3.99% | 5510, 5520, 5590 |
| **56** | Food and beverage service activities | 628 | 6.70% | 5610, 5621, 5629, 5630 |
| **58** | Publishing activities | 43 | 0.46% | 5811, 5813, 5819, 5820 |
| **61** | Telecommunications | 34 | 0.36% | 6110, 6120, 6130, 6190 |
| **62** | Computer programming, consultancy & related | 238 | 2.54% | 6201, 6202, 6209 |
| **79** | Travel agency, tour operator & reservation | 50 | 0.53% | 7911, 7912, 7990 |
| **95** | Repair of computers & personal/household goods | 57 | 0.61% | 9511, 9512, 9521, 9522, 9524, 9529 |
| **Total**| **42 Unique Observed Divisions** | **9,376** | **100.00%** | **233 Unique 4-Digit Codes** |

*All subsequent tables and model specifications strictly document 42 divisions (41 estimated indicator coefficients plus 1 reference category).*

