# Renewables vs. Firm Power — research

Slug: firm-power-vs-renewables
Scope: Grid architecture: solar and wind plus storage versus always-available generation.
Researched: 2026-11-27

## Overview

This topic is about the architecture of the electricity grid: how much a power system should rest on variable wind and solar, backed by batteries, transmission and flexible demand, and how much on “firm” generation that can run on command whatever the weather — hydro, nuclear, geothermal, gas, coal, and gas or biomass with carbon capture. The question is the shape of the whole system that keeps the lights on in every hour of the year, including the rare cold, dark, windless weeks Germans call Dunkelflaute, and the seconds after a fault when a grid must hold its voltage and frequency. It deliberately excludes the case for and against nuclear power as a technology (the nuclear-energy topic), the overall speed of decarbonization (net-zero-pace), the supply-side phase-out of fossil fuels (fossil-fuel-phaseout) and the mineral supply chains behind batteries and turbines (critical-minerals); each appears only where it changes the architecture argument. Rooftop solar economics and retail tariff design come in only as they bear on reliability.

Why now: on 20 March 2026 the expert panel convened by ENTSO-E, the association of European grid operators, published its final report on the 28 April 2025 blackout that cut power to continental Spain and Portugal for up to ten hours — “the most severe blackout incident on the European power system in over 20 years” (ENTSO-E, https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/; duration from Euronews, 20 March 2026, https://www.euronews.com/2026/03/20/perfect-storm-of-multiple-factors-behind-2025-iberia-power-blackout-experts-say). The panel found no single trigger but “a combination of many interacting factors”: oscillations, gaps in voltage and reactive-power control, and cascading generator disconnections in Spain. It faulted conventional plants that delivered less reactive power than the operator asked for, renewable plants running fixed power-factor control that could not respond to voltage swings, and the regulatory framework, and made 22 recommendations (pv magazine, 23 March 2026, https://www.pv-magazine.com/2026/03/23/entso-e-report-finds-systemic-failures-behind-2025-iberian-blackout/). Each side of this debate read the report as support. The same year kept the argument in the news: the US Department of Energy cited the winter 2026 cold period that included Winter Storm Fern when it renewed, on 14 November 2026, its emergency order keeping Michigan’s J.H. Campbell coal plant available through 12 February 2027 (https://www.energy.gov/node/4861402); PJM, the largest US grid, cleared its July 2026 capacity auction at the $325 per MW-day price cap and 6,831 MW short of its reliability requirement (https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); and by 2 September 2026 the European Commission had approved up to €35.2 billion in German state aid to buy mostly new hydrogen-ready gas plants as backup for a renewables-led grid (pv magazine, 2 September 2026, https://www.pv-magazine.com/2026/09/02/eu-approves-german-capacity-mechanism/).

The debate is live because the cheap part of the transition has arrived faster than the hard part has been settled. Wind and solar together supplied 17.3 percent of the world’s electricity in 2025, up from 4.5 percent in 2015, and stationary battery packs fell 45 percent in price in a single year, while electricity demand in rich countries is growing again for the first time in two decades, driven partly by data centers. What is unresolved is who covers the last hours: the long, correlated weather lulls, the winter peaks and the grid-stability services that spinning machines used to provide for free. The participants are grid operators and reliability regulators (ENTSO-E, NERC, AEMO, PJM, ERCOT), national governments pulling in different directions (the United States toward keeping coal and gas, the UK, Germany and Australia toward renewables backed by gas), utilities and developers, the energy-system modelers whose cost assumptions drive most of the conclusions (Princeton, Stanford, LUT University, the Royal Society), and think tanks on every side.

## Basics

Label: Wind and solar share of global electricity
Value: 17.3
Unit: percent of world generation
Viz: radial
Data year: 2025
Source label: Ember, Global Electricity Review 2026, “2025 in review”
Source URL: https://ember-energy.org/latest-insights/global-electricity-review-2026/2025-in-review/
Note: Wind and solar together generated 17.3 percent of the world’s electricity in 2025, up from 4.5 percent in 2015.
Context: Ember reports that renewables of all kinds reached 33.8 percent of world generation in 2025, overtaking coal at 33.0 percent for the first time, while gas fell to 21.8 percent. Solar grew by a record 636 TWh, 30 percent in a year, and wind by 205 TWh; together they covered almost all of the growth in world electricity demand. The remainder of the low-carbon supply is mostly hydropower and nuclear, the two large firm clean sources. The share matters for this debate because integration challenges are modest at low shares and grow as variable sources take over more of a system’s energy, and only a handful of grids have yet run with most of their energy from wind and solar.

Label: Capacity credit by resource type in the largest US grid
Value:
Unit: percent of nameplate capacity counted toward reliability (ELCC class rating)
Viz: ranked
Series: Nuclear 96; Coal 85; Gas combined cycle 78; 10-hour storage 78; Gas combustion turbine 67; Offshore wind 60; 4-hour storage 59; Onshore wind 34; Tracking solar 10; Fixed-tilt solar 7
Data year: 2026 (ratings for the 2028/29 delivery year)
Source label: PJM Interconnection, ELCC Class Ratings for the 2028/2029 Base Residual Auction
Source URL: https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf
Note: PJM counts a megawatt of nuclear as 0.96 MW of reliable capacity, gas combined cycle as 0.78 MW, onshore wind as 0.34 MW and tracking solar as 0.10 MW.
Context: Effective load carrying capability (ELCC) estimates how much each type of resource actually contributes in the hours when the grid is most likely to run short, so a resource that produces little in those hours rates low; the same analysis gives gas plants well under 100 percent because they can fail in extreme cold and depend on pipeline deliveries. Ratings differ sharply by region: in Lazard’s 2026 compilation of May 2026 grid-operator values, solar was credited at 51 percent in SPP and 39 percent in MISO but 12 percent in PJM and NYISO (https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/). The ratings also fall as a resource’s share grows, because each added solar farm produces at the same times as the last. Both camps cite these numbers: firm-power advocates as proof of the reliability gap, renewables advocates as proof that the gap is already priced and that no resource is perfectly firm.

Label: Capacity factor by generating technology, United States
Value:
Unit: percent of maximum possible annual output
Viz: ranked
Series: Nuclear 91.1; Geothermal 65.9; Gas combined cycle 58.7; Coal 48.8; Conventional hydro 34.4; Wind 33.8; Solar photovoltaic 24.0; Gas combustion turbine 13.6
Data year: 2025
Source label: US Energy Information Administration, Electric Power Monthly, Tables 6.07.A and 6.07.B
Source URL: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_6_07_b
Note: US reactors produced 91.1 percent of their maximum possible output in 2025, wind farms 33.8 percent and solar farms 24.0 percent.
Context: A capacity factor is actual annual output divided by what the plant would produce running flat out all year. For nuclear and geothermal it reflects reliability and low running costs; for wind and solar it reflects the weather; for gas combustion turbines and much of the coal fleet it reflects an economic choice to run only when prices are high. A low figure is therefore not the same as unreliability, and a high one is not the same as being available at the peak. The fossil rows are in Table 6.07.A (https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_6_07_a). The comparison explains why a gigawatt of solar and a gigawatt of nuclear are not interchangeable: matching a reactor’s annual energy takes roughly four gigawatts of solar, and matching its availability on a winter evening takes storage or something else.

Label: Levelized cost of new-build electricity, United States
Value:
Unit: US dollars per MWh, unsubsidized, midpoint of Lazard range
Viz: ranked
Series: Onshore wind 68; Utility solar 69; Geothermal 89; Gas combined cycle 90; Wind plus storage 95; Solar plus storage 109; Offshore wind 136; Gas peaking 210; Nuclear 215
Data year: 2026
Source label: Lazard, Levelized Cost of Energy+ version 19.0, July 2026
Source URL: https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/
Note: Lazard puts unsubsidized new onshore wind at $37 to $99 per MWh and utility solar at $40 to $98, against $51 to $129 for gas combined cycle and $175 to $255 for nuclear.
Context: Midpoints are computed here from Lazard’s ranges: solar plus storage $61 to $156, wind plus storage $49 to $140, geothermal $67 to $111, offshore wind $105 to $167, gas peaking $144 to $276. Every technology’s cost rose in the 2026 edition on capital costs, interest rates and tariffs, and Lazard notes that recent quotes for new gas combined-cycle plants ($2,400 to $2,600 per kW) are not yet reflected. Levelized cost compares the cost of energy, not the value of reliability, so Lazard runs a separate “cost of firming intermittency” analysis that adds the capacity a grid operator would need to back each renewable resource. In PJM, where solar is credited at 12 percent, that adds about $37 per MWh to an $86 unsubsidized solar cost, for about $123; Lazard’s summary is that “Even after incorporating these firming costs, renewables remain broadly cost-competitive with the LCOE of CCGTs,” while noting that it does not calculate firming costs for gas itself. The nuclear figure is derived from Vogtle 3 and 4, the only recently completed US reactors.

Label: Cost reduction from adding firm low-carbon power to a zero-carbon grid
Value: 10 to 62
Unit: percent lower electricity cost, across modeled fully decarbonized cases
Viz: range
Data year: 2018
Source label: Sepulveda, Jenkins, de Sisternes & Lester, “The Role of Firm Low-Carbon Electricity Resources in Deep Decarbonization of Power Generation,” Joule (2018)
Source URL: https://collaborate.princeton.edu/en/publications/the-role-of-firm-low-carbon-electricity-resources-in-deep-decarbo/
Note: Across nearly 1,000 modeled scenarios, having firm low-carbon resources available cut the cost of a fully decarbonized power system by 10 to 62 percent.
Context: The firm resources modeled were nuclear, gas with carbon capture and bioenergy, combined with wind, solar, batteries, demand flexibility and transmission. The study found these resources lowered costs in the large majority of cases once emissions fell below 50 gCO2 per kWh, and that the result depended heavily on uncertain technology costs. It is the most cited paper behind the clean-firm position. Studies from the 100 percent renewables community reach different conclusions mainly by assuming lower storage and hydrogen costs, more interregional transmission and more flexible demand; the Royal Society’s 2023 study of Great Britain (https://royalsociety.org/news-resources/projects/low-carbon-energy-programme/large-scale-electricity-storage/executive-summary/) found that adding nuclear would raise costs unless nuclear came in near the bottom of official cost projections.

Label: Long-term storage Great Britain would need on wind and solar alone
Value: 60 to 100
Unit: TWh of hydrogen storage capacity, 2050
Viz: range
Data year: 2023
Source label: Royal Society, Large-scale electricity storage (September 2023), executive summary
Source URL: https://royalsociety.org/news-resources/projects/low-carbon-energy-programme/large-scale-electricity-storage/executive-summary/
Note: Meeting Great Britain’s projected 2050 demand of 570 TWh a year from wind and solar would need roughly 60 to 100 TWh of hydrogen storage, depending on how much wind and solar is built.
Context: The figure comes from modeling 37 years of real weather, 1980 to 2016, and shows the scale of the multi-week problem: the upper end is more than a sixth of a year’s demand held in reserve, against which a four-hour battery fleet is tiny. The report proposes storing hydrogen in salt caverns, which Britain has in abundance, and finds that wind and solar plus such storage “compares very favourably with the cost of low-carbon alternatives,” at an average electricity cost of about £52 to £92 per MWh in 2021 prices. It also cautions that 37 years may not capture every rare weather event. The number is cited on both sides: by renewables advocates as a solvable engineering task, and by firm-power advocates as evidence of how much hidden infrastructure a weather-dependent grid needs.

Label: Price of lithium-ion battery packs for stationary storage
Value: 70
Unit: US dollars per kWh
Viz: bar
Data year: 2025
Source label: BloombergNEF, Lithium-Ion Battery Price Survey, 9 December 2025
Source URL: https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour/
Note: The average stationary-storage battery pack cost $70 per kWh in 2025, 45 percent less than in 2024.
Context: BloombergNEF reports that stationary storage became the cheapest battery segment for the first time, below the $108 per kWh average across all uses, driven by Chinese overcapacity and the shift to lithium iron phosphate chemistry. Ember estimates that global battery deployment grew 46 percent in 2025 to about 250 GWh (https://ember-energy.org/latest-insights/global-electricity-review-2026/). A pack is not a finished project: installed systems cost considerably more, and prices differ by market. Lazard’s 2026 US analysis found the levelized cost of four-hour utility storage rose that year, reversing earlier declines, because tariffs cut US access to low-cost Chinese cells (https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/). Lithium-ion batteries are economic for shifting energy by hours, not by weeks.

Label: Battery storage serving California’s grid
Value: 21,112
Unit: MW
Viz: ranked
Series: 2019 700; 2026 21,112 (highlight)
Data year: 2026
Source label: California Energy Commission, press release, 7 August 2026
Source URL: https://www.energy.ca.gov/news/2026-08/california-surpasses-21000-megawatts-battery-resources-supporting-states
Note: California had 21,112 MW of battery storage in August 2026, up from less than 700 MW in 2019.
Context: The total includes nearly 16,000 MW from 310 utility-scale systems in California, about 2,000 MW from facilities in Nevada and Arizona, and about 3,000 MW from more than 300,000 home and business batteries (the 2019 figure is given as “less than 700 MW”). The batteries charge on midday solar and discharge into the evening peak. The US Energy Information Administration reports that in the first five months of 2026 battery discharge in the CAISO grid tripled and gas generation fell 60 percent compared with the same months of 2024, while gas capacity stayed at about 29 GW (https://www.eia.gov/todayinenergy/detail.php?id=67784). California is the main real-world test of whether batteries can take over the daily evening role of gas; it does not yet test multi-day lulls, since gas capacity remains in place.

Label: South Australia’s electricity generation by source
Value:
Unit: percent of electricity generated in the state
Viz: ranked
Series: Wind 44.5; Rooftop solar 22.4; Gas 20.8; Larger solar 10.1
Data year: 2024-25 financial year
Source label: AEMO, 2025 South Australian Electricity Report
Source URL: https://www.aemo.com.au/-/media/files/electricity/nem/planning_and_forecasting/sa_advisory/2025/2025-south-australian-electricity-report.pdf
Note: Wind supplied 44.5 percent and solar about 32.5 percent of South Australia’s electricity in 2024-25, with gas at 20.8 percent.
Context: South Australia, which has no coal plants, is among the highest wind-and-solar systems in the world and the standard exhibit for what a renewables-led grid looks like in practice. It is not an island: it trades power with Victoria and New South Wales over interconnectors, keeps gas plants on standby and, since four synchronous condensers were commissioned in 2021, requires fewer large spinning generators online to keep the system stable. AEMO reports that wholesale prices in the state averaged A$105.14 per MWh in 2024-25, up 30 percent, with volatility driven by periods of cold weather, low wind and solar and interconnector limits.

Label: Storage cost needed to replace firm generation
Value: 20
Unit: US dollars per kWh of energy capacity, maximum for at least a 10 percent cost saving
Viz: bar
Data year: 2021
Source label: Sepulveda, Mallapragada, Jenkins, Edington & Lester, “The design space for long-duration energy storage in decarbonized power systems,” Nature Energy (2021)
Source URL: https://collaborate.princeton.edu/en/publications/the-design-space-for-long-duration-energy-storage-in-decarbonized/
Note: Long-duration storage must cost $20 per kWh of energy capacity or less to cut electricity costs by 10 percent or more, and $1 per kWh or less to replace all modeled firm low-carbon generation.
Context: The study modeled storage technologies with durations of days rather than hours, such as iron-air batteries, hydrogen in caverns or thermal storage, and found that the cost of the energy reservoir and round-trip efficiency mattered most. It found full displacement of firm generation harder still in northern climates with electrified heating, where demand peaks in winter. For comparison, BloombergNEF’s 2025 average for a stationary lithium-ion pack was $70 per kWh, before installation. The thresholds are the clearest statement of what the storage side would need to win outright.

Label: Peak German wholesale price during a winter wind and solar lull
Value: 936
Unit: euros per MWh, day-ahead market, single hour
Viz: bar
Data year: 2024
Source label: SMARD (Bundesnetzagentur), “Study of electricity price peaks completed,” 3 November 2025
Source URL: https://www.smard.de/en/study-of-electricity-price-peaks-completed-218346
Note: On 12 December 2024, from 5 to 6 p.m., German day-ahead power traded at 936 euros per MWh during a Dunkelflaute, a spell of almost no wind and sun.
Context: Germany’s grid regulator and competition authority investigated the November and December 2024 price spikes and found no indication of antitrust breaches; nearly all dispatchable plants were running. The Bundesnetzagentur’s press release puts the 2024 average short-term wholesale price at about 79 euros per MWh and says prices rose above 300 euros for a time in both the November and December episodes (https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2025/20251021_Preisspitzen.html). Short price spikes affect few households directly but signal scarcity. The episode is a reference point for both sides: firm-power advocates cite it as the cost of weather dependence; renewables advocates note the system kept the lights on and that the spikes are what pays for storage and flexible demand.

Label: Cost of Spain’s “reinforced” grid operation after the blackout
Value: 422
Unit: million euros, May to October 2025
Viz: bar
Data year: 2025
Source label: Red Eléctrica, press release, 5 November 2025
Source URL: https://www.ree.es/en/press-office/news/press-release/2025/11/la-programacion-reforzada-representa-el-2-34-por-ciento-de-los-costes-totales-sistema-electrico
Note: Red Eléctrica put the cost of its reinforced scheduling from May to October 2025 at €422 million, 2.34 percent of the Spanish system’s total costs of more than €18 billion.
Context: Since 30 April 2025 Spain’s operator has scheduled more conventional plants to stay online for voltage control; the Catalan daily Ara reported in October 2025 that this meant keeping more than twenty gas combined-cycle plants available (https://en.ara.cat/economy/red-electrica-estimates-the-cost-of-reinforcing-the-electrical-system-since-the-blackout-at-317-million-euros_1_5531132.html). The figure is what it costs, in one large grid, to buy back with spinning machines a stability service that the post-blackout report says inverter-based plants could also provide if rules required it. Spain’s energy regulator CNMC approved a revised voltage-control procedure, P.O. 7.4, in July 2026 to let more plants of 1 MW or more, including renewables, provide that service (https://cnmc.es/sites/default/files/editor_contenidos/Notas%20de%20prensa/2026/20260710_NP_P.O.7.4_Control_tensi%C3%B3n.pdf).

Label: Price of reliable capacity in PJM’s 2028/29 auction
Value: 325
Unit: US dollars per MW-day of unforced capacity
Viz: bar
Data year: 2026 (auction held July 2026 for delivery 2028/29)
Source label: PJM Interconnection, 2028/2029 Base Residual Auction Report
Source URL: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
Note: PJM’s auction cleared at its $325 per MW-day price cap in every zone and procured 138,318 MW, 6,831 MW short of its reliability requirement.
Context: PJM, the largest US grid operator, spanning the mid-Atlantic and much of the Midwest, holds auctions to buy capacity about three years ahead. The prior auction also cleared at its cap, $333.44, and was 6,516 MW short. The reliability requirement rose from 152,400 MW to 156,013 MW. The price was held down by a temporary cap and floor, so an uncapped auction would have cleared higher. The result is read in opposite ways: as proof that the market is not building enough dispatchable capacity, or as proof that slow interconnection is keeping cheaper resources out.

Label: Planned new US generating capacity by type
Value:
Unit: GW planned for 2026
Viz: ranked
Series: Solar 43.4; Battery storage 24.0; Wind 11.8; Natural gas 6.3
Data year: 2026
Source label: US Energy Information Administration, Today in Energy, 20 February 2026
Source URL: https://www.eia.gov/todayinenergy/detail.php?id=67205
Note: Developers planned 86 GW of new US utility-scale capacity for 2026, of which solar was 51 percent, batteries 28 percent and wind 14 percent; gas was 6.3 GW.
Context: The US added 53 GW in 2025, the most since 2002, including 27.2 GW of solar and a record 15 GW of batteries. The mix of what is actually being built is the market’s answer to the cost and speed question: solar and batteries can be built in one to two years, while new gas turbines face multi-year order backlogs and new reactors take far longer. Planned additions often slip, and Lazard notes that the One Big Beautiful Bill Act of 2025 added phase-out provisions to the federal wind and solar tax credits, which shapes when projects are timed.

Label: Capacity waiting to connect to the US grid
Value:
Unit: GW of active interconnection requests, end of 2025
Viz: ranked
Series: Solar 773; Storage 749; Gas 253; Wind 220; Nuclear 10; Geothermal 5
Data year: 2025
Source label: Lawrence Berkeley National Laboratory, Queued Up: 2026 Edition
Source URL: https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf
Note: At the end of 2025, 2,061 GW of projects were seeking connection to the US grid, more than the entire installed US fleet of 1,374 GW; solar and storage made up most of it.
Context: The queue fell 10 percent in 2025 as more than 750 GW withdrew and about 600 GW applied. Gas requests rose 86 percent to 253 GW, the only major category to grow, while solar, storage and wind each fell by 16 to 19 percent. Nuclear (about 10 GW) and geothermal (about 5 GW) are small but growing. Most queued projects are never built; the report notes that only a small fraction of the capacity in queues in past years reached commercial operation. The queue is both evidence of investor demand for renewables and storage and the bottleneck the performance camp says matters more than the choice of technology.

Label: Gas plants’ share of generation lost in Winter Storm Elliott
Value: 63
Unit: percent of incremental unplanned MW outages
Viz: radial
Data year: 2022 (report October 2023)
Source label: FERC, NERC and Regional Entity staff, Inquiry into Bulk-Power System Operations During December 2022 Winter Storm Elliott
Source URL: https://www.ferc.gov/sites/default/files/2023-11/24_Winter-Storm_Elliot_1107_1300.pdf
Note: At the worst point of Winter Storm Elliott, 90,500 MW of generation was unexpectedly out at once, and gas-fired units accounted for 63 percent of the incremental unplanned loss by MW.
Context: The inquiry found that 1,702 generating units had outages, derates or failures to start, of which 47 percent were gas-fired, 21 percent wind, 12 percent coal and 3 percent solar. Ninety-six percent of failures traced to three causes: mechanical and electrical problems, freezing and fuel supply. The February 2021 Texas blackout followed a similar pattern. Cold-weather failures are the strongest evidence that “firm” is a matter of degree: dispatchable plants can be weather-dependent too, through frozen equipment and gas supply. The 2026 joint review of Winter Storms Fern and Gianna reported no significant disruption in either the gas or electric system and credited winterization, preparation and the Energy Secretary’s emergency orders (American Public Power Association, 10 September 2026, https://www.publicpower.org/periodical/article/ferc-nerc-review-shows-bulk-power-system-improvements-preparation-and-coordination-during-winter).

Label: Gas reserve Britain plans to keep for a clean power system
Value: 35
Unit: GW of unabated gas capacity held in reserve to 2030
Viz: bar
Data year: 2024 (plan published December 2024)
Source label: UK Department for Energy Security and Net Zero, Clean Power 2030 Action Plan, main report
Source URL: https://www.gov.uk/government/publications/clean-power-2030-action-plan/242aa00e-a82e-4f29-a785-9d7d690a1230
Note: Britain plans to keep an expected 35 GW of gas plants in reserve while cutting gas to about 4 percent of generation by 2030.
Context: The plan, based on advice from the National Energy System Operator, is the clearest national statement of the renewables-plus-backup architecture: offshore and onshore wind and solar supply most energy, 23 to 27 GW of batteries and other flexible capacity handle daily balancing, and the gas fleet shifts from running almost every day to a strategic reserve used when needed. Germany’s 2026 capacity mechanism and Australia’s 2026 Integrated System Plan follow the same logic. Paying to keep a large fleet idle most of the year is the cost of that insurance, and the question of who pays for it is part of the debate.

Label: Share of US electricity used by data centers
Value: 4.4 to 12
Unit: percent of US electricity, 2023 actual to 2028 projected high case
Viz: range
Data year: 2023 actual; 2028 projection
Source label: US Department of Energy, summarizing Lawrence Berkeley National Laboratory’s 2024 United States Data Center Energy Usage Report, 20 December 2024
Source URL: https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers
Note: Data centers used about 4.4 percent of US electricity in 2023, 176 TWh, and are projected to use 6.7 to 12 percent by 2028, 325 to 580 TWh.
Context: Data centers want power around the clock, which is why technology companies have signed contracts for nuclear restarts, geothermal and gas plants as well as large amounts of solar, wind and storage. Projections vary widely and depend on chip efficiency and how many announced projects are built. Data center demand is the main reason PJM’s reliability requirement and the Energy Department’s warnings of shortfalls have risen. Flexible data centers that can cut load during grid emergencies are one of the resources the performance camp points to.

Label: Blackout risk increase projected by the US Energy Department
Value: 100
Unit: times higher expected outage hours in 2030 than today, in DOE’s retirement scenario
Viz: bar
Data year: 2025 (report published 7 July 2025)
Source label: US Department of Energy, Resource Adequacy Report: Evaluating the Reliability and Security of the US Electric Grid
Source URL: https://www.energy.gov/articles/department-energy-releases-report-evaluating-us-grid-reliability-and-security
Note: The Energy Department projects that “blackouts could increase by 100 times in 2030” if 104 GW of firm generation retires as planned, noting that of 209 GW of planned new capacity, only 22 GW is firm.
Context: The report, prepared under a presidential executive order, is the analytical basis the Energy Department cites for its emergency orders keeping coal plants open; Utility Dive reports that, even with no retirements, DOE’s model found outage risk in several regions rising more than 30-fold. Caitlin Marquis of Advanced Energy United said it “appears to exaggerate the risk of blackouts” and gives too little credit to wind, solar and batteries, and the Sierra Club and Earthjustice criticized its methodology (Utility Dive, https://www.utilitydive.com/news/load-growth-plant-retirements-blackouts-doe/752408/). The figure is a modeled projection by one party to the debate, not an observed outcome.

Label: Cost of near-constant solar power in a sunny city
Value: 104
Unit: US dollars per MWh, for 97 percent of hours at a constant 1 GW
Viz: bar
Data year: 2024 cost basis (published June 2025)
Source label: Ember, “Solar electricity every hour of every day is here and it changes everything,” 21 June 2025
Source URL: https://ember-energy.org/latest-insights/solar-electricity-every-hour-of-every-day-is-here-and-it-changes-everything/
Note: Ember estimates that solar plus batteries in Las Vegas could supply a constant 1 GW for 97 percent of the year’s hours at about $104 per MWh.
Context: The design pairs about 5 kW of solar panels with 17 kWh of battery for each kilowatt of round-the-clock output. Ember puts the cost 22 percent below its estimate of a year earlier and below its comparison figures for coal ($118) and nuclear ($182), using global average equipment costs. The same analysis finds a cloudier city such as Birmingham, England, gets only 62 percent of the way to constant supply, and Ember notes that seasonal demand and cloudy weeks limit the approach. Ember is a clean-energy think tank; the estimate is a modeled design, not an operating plant, and the last 3 percent of hours is precisely what the firm-power side says costs the most.

## Questions

Question: Does the cheapest clean grid need a large share of always-available clean power?
Kind: empirical
Poles: Clean firm needed / Storage and overbuild suffice
Why contested: System models disagree depending almost entirely on input assumptions: the future cost of storage, hydrogen and transmission, the cost of new nuclear and geothermal, how flexible demand becomes and how many weather years are modeled. Sepulveda and colleagues (2018) found firm low-carbon resources cut the cost of a zero-carbon grid by 10 to 62 percent; the Royal Society (2023) found that for Great Britain wind and solar with hydrogen storage was cheaper than adding nuclear unless nuclear costs came in low. No large grid has yet run at near-zero emissions on either architecture, outside hydro- and nuclear-rich systems such as Norway, Quebec and France.
Case for clean firm needed: The last 10 to 20 percent of emissions is a different problem from the first 80. Wind and solar are cheap per megawatt-hour, but their value falls as they saturate the hours when they already produce, and covering a two-week winter lull with storage means building reservoirs that are used a few times a year. Every additional percentage point of decarbonization costs more with variable resources alone and less with a resource that runs whenever needed. Models that exclude firm power require very large overbuilds of wind, solar and transmission, as well as long-duration storage at costs not yet seen. Including firm options is a hedge: if storage gets very cheap, little firm power gets built; if it does not, the grid is not stuck.
Case for storage and overbuild: The models that favor firm power were built with yesterday’s costs. Solar and batteries have beaten every projection for fifteen years, stationary battery packs fell 45 percent in 2025 alone, and nuclear and carbon capture have gone the other way. A grid spread over a continent, with flexible demand from electric vehicles, heat pumps and data centers, faces much smaller weather risk than a single country, and the remaining lulls can be covered by modest amounts of hydrogen or other long-duration storage at a lower total cost than a fleet of reactors. The hedge argument cuts both ways: committing billions to firm plants that take a decade to build is itself a bet, and a worse one.

Question: Can storage, rather than power plants, cover multi-day and seasonal shortfalls at reasonable cost?
Kind: empirical
Poles: Long storage will scale / Firm backup still needed
Why contested: Lithium-ion batteries now handle the daily cycle in California, Texas and South Australia, but they are uneconomic for weeks. The technologies that would cover a winter lull — hydrogen in salt caverns, iron-air batteries, thermal storage, pumped hydro — exist at small scale or in limited geography. Sepulveda and colleagues (2021) found long-duration storage must cost $20 per kWh or less to cut system costs by at least 10 percent and $1 per kWh to replace firm generation entirely.
Case for long storage scaling: The same skepticism was aimed at four-hour batteries a decade ago, and they are now the second-largest category of new US capacity. Hydrogen storage in salt caverns is an old technology used by the chemicals industry; the Royal Society found Great Britain has more than enough cavern capacity for the 60 to 100 TWh it would need. Multi-day iron-air batteries are entering commercial service, and early deployment is what drives costs down. Weather lulls are also more predictable and less correlated across a large interconnected area than critics assume.
Case for firm backup: The thresholds are punishing. Seasonal storage is used once or twice a year, so its capital must be almost free to compete, and hydrogen loses well over half its energy round trip. No country has built seasonal storage at the scale needed, and the timelines for doing so look much like those for nuclear. Meanwhile, a gas plant that runs a few hundred hours a year, or a geothermal or nuclear plant that runs all year, already solves the problem. Betting reliability on a storage technology that has not been built at scale is the gamble, not the alternative.

Question: Can a grid stay stable with few spinning generators?
Kind: empirical
Poles: Inverters can do it / Spinning machines essential
Why contested: Large synchronous generators — the spinning turbines of hydro, nuclear, gas and coal plants — provide inertia, short-circuit current and voltage support automatically. Wind, solar and batteries connect through inverters, which can provide some of these services only if they are designed and required to. The Iberian blackout report found failures on both sides: conventional plants that did not deliver the reactive power asked of them, and renewable plants on fixed power-factor control that disconnected under rising voltage.
Case that inverters can do it: The Iberian report is not a verdict against renewables; ENTSO-E’s panel listed voltage control, oscillations and rules, not the share of solar, among the causes, and its president said, “There is no single cause.” Grid-forming inverters can supply synthetic inertia and voltage control faster than mechanical machines, and batteries already provide fast frequency response in Britain, Australia and Texas. South Australia runs for long periods at very high wind and solar shares using synchronous condensers — spinning machines that burn no fuel. The fix is technical standards and markets for stability services, which Spain has begun adopting.
Case that spinning machines are essential: A blackout of an entire peninsula, on a sunny spring day with very high solar output, is exactly what engineers warned about. The physical stability of a grid has always rested on the inertia of large rotating machines, and the replacements are still being proven at scale. Spain’s response was to keep more gas plants online for voltage control at a cost of €422 million in six months — the market’s own verdict on what the system needed. Until grid-forming inverters have run a large system through a real crisis, keeping synchronous generation is prudent.

Question: Is the low price of wind and solar misleading once the cost of backing them up is counted?
Kind: empirical
Poles: Hidden costs are large / Integration costs are modest
Why contested: Levelized cost compares the cost of energy produced, not the cost of a reliable system. Studies disagree about the size of integration costs — backup capacity, storage, transmission, balancing reserves and curtailment — and about who should be charged for them. Lazard’s 2026 analysis found that firmed renewables remain broadly competitive with new gas, but it does not calculate a firming cost for gas, and the results vary sharply by region.
Case that hidden costs are large: Cheap energy that arrives at the wrong time is not cheap electricity. As wind and solar shares rise, their output clusters into the same hours, prices collapse when they produce and spike when they do not, and someone has to pay for the backup fleet, the extra transmission and the stability services. The Texas Public Policy Foundation estimates ERCOT customers pay at least $2 billion a year in costs driven by wind and solar volatility. Electricity prices in heavily renewable systems such as Germany and South Australia have not fallen as the levelized numbers would predict.
Case that integration costs are modest: Every resource needs backup: reactors refuel and trip, gas plants freeze and lose fuel, and a large plant failing is itself a reliability event the grid must cover. When grid operators’ own accreditation is applied, Lazard still finds firmed wind and solar competitive with new gas. Fuel price shocks, not renewables, drove the 2022 price spikes in Europe. High prices in Germany reflect taxes, network charges and gas costs, and the hidden costs of fossil generation — fuel volatility, air pollution and climate damage — are larger than any integration cost.

Question: Should countries keep or build gas plants as insurance for a renewables-led grid?
Kind: value
Poles: Keep gas as insurance / Phase gas out quickly
Why contested: Britain, Germany and Australia all plan to keep or build gas capacity as backup, running only a few percent of the time. Gas that rarely runs emits little, but every new plant is a 30- or 40-year asset with fuel contracts and pipeline commitments, and climate advocates see a lock-in risk. The disagreement is about how to weigh a small, certain emissions cost against a rare but severe reliability risk.
Case for keeping gas as insurance: An idle gas turbine is the cheapest insurance policy a grid can buy against the rare two-week lull or the failure of an untested technology. If it runs 4 percent of the time, as Britain plans, its emissions are a small fraction of today’s, and the plants can later burn hydrogen or capture their carbon. Refusing that insurance to make a symbolic point raises the risk of blackouts, and blackouts are what would turn the public against the transition.
Case for phasing gas out: Insurance has a premium, and gas capacity is not free: Germany’s scheme alone may cost up to €35.2 billion in state aid. Once built, gas plants and pipelines create interests that lobby to run them more, and hydrogen conversion is an untested promise. Gas plants also fail in the extreme cold the insurance is meant for, as Winter Storms Uri and Elliott showed. The same money spent on storage, demand response and interconnection buys reliability without lock-in.

Question: Should grids pay for reliability by plant type or by measured performance?
Kind: value
Poles: Reward firm plant types / Pay for proven performance
Why contested: Policy often treats “baseload” or “dispatchable” plants as a category deserving support — through the US Energy Department’s emergency orders, capacity payments or long-term contracts. Grid operators increasingly accredit every resource by how it performs in risky hours, which gives gas and coal less than full credit and wind, solar and storage partial credit. The argument is about whether reliability is a property of a plant type or of a whole portfolio.
Case for rewarding firm plant types: Accreditation models are only as good as their assumptions, and they systematically overrate resources that have never been tested in a true crisis. A plant with fuel on site that runs on command offers a kind of certainty a statistical estimate does not. When markets fail to value that certainty, as falling reserve margins in PJM and the Midwest suggest, policymakers are right to keep such plants available rather than wait for a blackout to prove the models wrong.
Case for paying for performance: There is no such thing as a perfectly firm resource. During Winter Storm Elliott gas plants accounted for 63 percent of the generation lost by MW, and during Winter Storm Fern wind and solar across the SPP, MISO and PJM markets delivered nearly twice their accredited output while gas underperformed, according to Grid Strategies. Paying by label rewards plants that fail when needed and penalizes those that deliver. Technology-neutral standards for capacity, stability and fuel security get reliability at the lowest cost.

Question: Can new clean firm technologies be built fast enough to matter before 2040?
Kind: empirical
Poles: Firm arrives in time / Too slow to matter
Why contested: Next-generation geothermal, small reactors, nuclear restarts and gas with carbon capture all have first projects under way and large corporate contracts, but few are operating. Solar and batteries can be built in one to two years; new firm plants take five to fifteen. Whether clean firm power arrives in time to shape the grids being built now is a forecast, not a fact.
Case that firm arrives in time: Demand from data centers has created an order book that clean firm technologies never had, with technology companies signing contracts for geothermal, restarts and small reactors. Enhanced geothermal borrowed its drilling techniques from the shale industry and is following a shale-like learning curve. The 2030s are the decade when coal retirements and electrification will need firm capacity most, and that is exactly when the first fleets will be delivering.
Case that it is too slow: Every forecast of imminent clean firm power has slipped: carbon capture plants have closed, small reactor projects have been canceled for cost, and new gas turbines are back-ordered for years. Meanwhile solar, wind and batteries are being added at record rates and will define the shape of most grids by 2035. Planning a grid around technologies that may arrive late risks leaving coal running longer, which is the worst outcome for both reliability and climate.

Question: How much should consumers pay to make blackouts rarer?
Kind: value
Poles: Pay for higher margins / Accept more managed risk
Why contested: Most grids plan to a standard such as one day of lost load in ten years, a convention dating from the mid-twentieth century. Raising margins costs money; relaxing them, or relying on paid demand reductions in emergencies, saves money but asks customers to tolerate more interruptions. The right standard depends on how one values a rare, possibly deadly event against a certain, broad cost.
Case for higher margins: Electricity now runs heating, transport, hospitals and the economy itself, so the cost of a blackout keeps rising while the cost of spare capacity is spread thinly across every bill. The Texas blackout of 2021 and the Iberian blackout of 2025 showed how quickly a failure becomes a disaster. With demand rising and the resource mix changing faster than ever, the margin for error should grow, not shrink.
Case for accepting managed risk: Reliability standards are rarely tested against their cost, and the last increments of reliability are extremely expensive. Many large customers, including data centers, would accept occasional curtailment for lower prices, and paying them to do so is far cheaper than building plants for a few hours a decade. A transparent, economic reliability standard, as the Energy Systems Integration Group recommends, would let the public choose the trade-off rather than leaving it to legacy rules.

## Positions

Camp: Build mostly renewables and keep gas plants as backup
Adherents: UK Department for Energy Security and Net Zero, Clean Power 2030 Action Plan — https://www.gov.uk/government/publications/clean-power-2030-action-plan/242aa00e-a82e-4f29-a785-9d7d690a1230 ; German Federal Ministry for Economic Affairs and Energy under Katherina Reiche, power plant strategy (as reported by Clean Energy Wire) — https://www.cleanenergywire.org/news/germany-says-new-gas-power-plants-will-be-online-2031-following-eu-deal ; also the Australian Energy Market Operator’s 2026 Integrated System Plan, the Australian government, Britain’s National Energy System Operator and most European utilities.
The case in the camp’s own voice: Wind and solar are now the cheapest way to produce electricity, and the fastest to build, so they should supply most of it. Batteries handle the daily cycle, interconnectors and flexible demand handle much of the rest, and for the rare cold, still, dark week we keep a fleet of gas plants that sits idle most of the year. That is not a failure of ambition; it is how every system planner manages risk. Britain will hold an expected 35 GW of gas in reserve while cutting gas to about 4 percent of generation; Germany is buying new hydrogen-ready plants that must be climate-neutral by 2045. The emissions from a plant that runs a few hundred hours a year are small, the insurance is cheap compared with a blackout, and it buys time for long-duration storage, hydrogen or carbon capture to prove themselves. As Reiche put it, in Clean Energy Wire’s translation, the tenders mean “we are laying the foundation for a secure electricity supply in Germany in the future.”
Best evidence: Britain’s plan, based on the system operator’s modeling, keeps “security of supply” with “an expected 35 GW of unabated gas reserve capacity” alongside 23 to 27 GW of batteries. South Australia gets about three-quarters of its power from wind and solar and keeps gas at about a fifth, with no coal. AEMO’s 2026 Integrated System Plan for Australia’s eastern grid identifies renewables, storage and firming as the least-cost route as coal closes (Clean Energy Council summary of the December 2025 draft, https://cleanenergycouncil.org.au/news-resources/aemo-s-2026-integrated-system-plan-shows-renewables-rollout-is-the-least-cost-pathway), with gas as part of the firming [unverified against the final June 2026 plan, whose page blocked retrieval]. California’s batteries have cut CAISO gas generation by 60 percent between the first five months of 2024 and 2026 while its gas capacity stayed at about 29 GW in reserve.
Answer to the strongest objection — that new gas plants lock in emissions and stranded assets: The plants are built for capacity, not energy; their contracts pay them to be available, not to run. Germany requires them to be hydrogen-ready and climate-neutral by 2045, and Britain’s gas reserve shrinks as storage proves itself. The alternative is to bet reliability on technologies not yet built at scale, and a single large blackout would do more damage to public support for decarbonization than a few percent of gas generation ever could.

Camp: Keep dispatchable plants as the grid’s backbone
Adherents: US Department of Energy under Secretary Chris Wright — https://www.energy.gov/articles/department-energy-releases-report-evaluating-us-grid-reliability-and-security ; Texas Public Policy Foundation’s Life:Powered campaign (Brent Bennett) — https://www.texaspolicy.com/press/new-research-reliability-standards-for-wind-and-solar-will-save-texas-ratepayers-billions ; also America’s Power and other coal-industry groups, the Heritage Foundation, and nuclear-first advocates such as Environmental Progress, who want reactors rather than fossil plants as the backbone.
The case in the camp’s own voice: A grid exists to deliver power every hour, including the worst hour of the worst winter, and the only resources that can promise that are plants you can turn on: coal, gas, nuclear and hydro. For two decades subsidies have paid for wind and solar while reliable plants were retired early, and now demand is rising faster than at any time in a generation. The Energy Department’s analysis found that if 104 GW of firm generation retires by 2030 while only 22 GW of new firm capacity arrives, “blackouts could increase by 100 times.” Weather-dependent sources make the grid cheaper on paper and fragile in practice, and their hidden costs — reserves, backup, transmission — are passed on to every customer. Wright calls the alternative “the unstable and dangerous path of energy subtraction.” Keep the existing plants running, build new gas and nuclear, and make intermittent generators pay for the reliability they consume.
Best evidence: PJM’s 2028/29 capacity auction cleared at its price cap and 6,831 MW short of the reliability requirement, the second shortfall in a row. PJM accredits nuclear at 96 percent and coal at 85 percent against 34 percent for onshore wind and 7 to 10 percent for solar. TPPF reports that wind in ERCOT averaged 18 percent availability in peak demand hours in 2024, against 85 to 96 percent for the thermal fleet. Germany paid 936 euros per MWh in a Dunkelflaute hour; Spain kept extra gas plants online after its blackout at €422 million in six months. Announcing the November 2026 renewal of the Campbell order, Wright said that keeping such coal plants available “has prevented blackouts and likely saved lives.”
Answer to the strongest objection — that gas and coal plants themselves failed in Uri and Elliott: Those failures were real and are being fixed through winterization rules and fuel contracts, and the 2026 storms passed without major disruption once those fixes and the emergency orders were in place. A gas plant that freezes can be weatherized; a solar panel cannot be made to produce at night, and a wind turbine cannot be made to turn in a windless high-pressure system. Fixable failures are not the same as structural ones.

Camp: Run the grid on renewables, storage and transmission
Adherents: Mark Z. Jacobson and Stanford’s Atmosphere/Energy Program, 100 percent wind-water-solar roadmaps — https://web.stanford.edu/group/efmh/jacobson/Articles/I/WWS-145-Countries.html ; LUT University (Christian Breyer) and co-authors of the 100 percent renewable energy research community — https://www.lut.fi/en/news/researchers-agree-world-can-reach-100-renewable-energy-system-2050 ; also Greenpeace, the Energy Watch Group, Australia’s Climate Council and many solar and storage developers.
The case in the camp’s own voice: The idea that grids need “baseload” plants is a habit, not a law of physics. What a grid needs is enough energy and flexibility in every hour, and that can now be delivered by wind and solar spread over wide areas, batteries for the daily cycle, hydro and long-duration storage for the rest, strong interconnections, and demand that responds to price. Hundreds of peer-reviewed studies find that such systems work; as Breyer puts it, “the entire energy system demand can be met based on renewables.” They are also the cheapest: Jacobson’s 145-country study found that converting all energy to wind, water and solar would cut private annual energy costs by about 63 percent, mostly because electric machines waste less energy than combustion. New nuclear and carbon capture are too slow and too expensive to matter for the climate and divert money from what works now. The task is to build, not to wait for firm technologies that keep failing to arrive.
Best evidence: Wind and solar met 99 percent of global electricity demand growth in 2025 (Ember). Stationary battery packs fell 45 percent in price in one year, to $70 per kWh, and California’s battery fleet grew from under 700 MW in 2019 to 21,112 MW in 2026. The Royal Society’s 2023 study of Great Britain, using 37 years of weather data, found that wind and solar with hydrogen storage “compares very favourably with the cost of low-carbon alternatives,” and that adding nuclear would raise costs unless nuclear came in near the bottom of official projections. Ember estimates solar and batteries can supply constant power in Las Vegas 97 percent of the time at $104 per MWh.
Answer to the strongest objection — that weeks-long lulls make a fully renewable grid unaffordable or unsafe: The lulls are real and they are bounded. They are known from decades of weather records, they are smaller over a continent than over a country, and they are covered by a combination of hydro, interconnection, flexible demand and long-duration storage, which the Royal Society found Britain can supply from salt caverns. The Iberian blackout was caused by voltage-control rules, not by too much solar, and it is fixed by requiring inverters to provide voltage support, as Spain is now doing.

Camp: Pair renewables with clean firm power
Adherents: Jesse Jenkins and the Princeton ZERO Lab, with MIT co-authors of the 2018 firm-power study — https://news.mit.edu/2018/adding-power-choices-reduces-cost-risk-carbon-free-electricity-0906 ; Clean Air Task Force — https://www.catf.us/resource/clean-firm-electricity-technologies-why-what-how/ ; also the Breakthrough Institute, Fervo Energy and other geothermal developers, and technology companies such as Google buying around-the-clock clean power.
The case in the camp’s own voice: Wind, solar and batteries should do most of the work, and they will. But the cheapest zero-carbon grid is not the one with the cheapest megawatt-hour; it is the one that covers the hardest hours at the lowest total cost, and for that it needs some clean power that runs regardless of weather: geothermal, nuclear, hydro, gas or bioenergy with carbon capture, or long-duration storage that behaves like them. Without it, the cost of the last emissions rises steeply, because you must overbuild wind, solar and storage for a few weeks a year. Relying on wind, solar and batteries alone, Jenkins says, means “going all in” and “betting the planet on achieving very low costs for all of these resources.” The answer is not to pick a firm technology but to keep several in play, by paying for clean firm capacity as an attribute, so the cheapest one wins.
Best evidence: Across nearly 1,000 modeled scenarios, Sepulveda and colleagues found that firm low-carbon resources cut the cost of a fully decarbonized grid by 10 to 62 percent. Their 2021 follow-up found long-duration storage would have to cost $1 per kWh to fully replace firm generation, against $70 per kWh for today’s cheapest stationary battery packs. CATF notes that clean firm resources typically run 50 to 100 percent of the time against 20 to 50 percent for variable renewables. Geothermal runs at a 65.9 percent capacity factor in the US and nuclear at 91.1 percent, and both are accredited near the top of PJM’s scale.
Answer to the strongest objection — that clean firm technologies are too expensive and too slow: Some are, today. That is the reason to build the first projects now, because the costs of every technology in the grid fell only after deployment, and the firm resource needed in the late 2030s has to be demonstrated in the 2020s. We do not ask for any single technology to be favored; we ask that clean firm capacity be procured competitively, so if storage gets cheap enough, it wins.

Camp: Pay for reliability by performance, not plant type
Adherents: Energy Systems Integration Group, Redefining Resource Adequacy for Modern Power Systems — https://www.esig.energy/attachment/serve/esig-redefining-resource-adequacy-fact-sheet-2021 ; Niskanen Center and Grid Strategies (Michael Goggin), Winter Storm Fern report — https://gridstrategiesllc.com/wp-content/uploads/Niskanen-Grid-Strategies-Fern-Report.pdf ; also Advanced Energy United and many grid planners who accredit resources by effective load carrying capability.
The case in the camp’s own voice: “Renewables versus firm power” is the wrong question, because firmness is not a property any plant has. As ESIG puts it, “There is no such thing as perfect capacity.” Gas plants freeze and lose fuel, reactors trip, coal piles freeze, wind and solar vary, batteries run down. What matters is how each resource performs in the specific hours when the grid is at risk, which is now measurable, and what the system needs: energy, capacity in risky hours, voltage and frequency control, and the ability to restart. Define those services precisely, accredit every resource by its measured contribution, model many weather years, count transmission and flexible demand as resources, and let them compete. The architecture will follow, and it will be whatever is cheapest and most reliable in each region, rather than what a label says.
Best evidence: During Winter Storm Elliott gas-fired units accounted for 63 percent of the incremental generation lost by MW, according to FERC and NERC. During Winter Storm Fern, Grid Strategies found, wind and solar across SPP, MISO and PJM delivered over 38,000 MW against 21,000 MW of accredited capacity, while gas fell 52,000 MW short of its accreditation. PJM already rates gas combined cycle at 78 percent and combustion turbines at 67 percent, not 100. The Iberian blackout panel found faults in both conventional and renewable plants and in the rules, and its recommendations are about services — voltage control, oscillation damping, disconnection settings — not about which plants to build.
Answer to the strongest objection — that this is technocratic evasion while demand outruns supply: The shortfalls now worrying regulators come largely from the processes this camp would fix. Over 2,000 GW of projects sit in US interconnection queues, more than the entire installed fleet; emergency orders keep plants online that, by Grid Strategies’ count, provided minimal support in Fern; and label-based subsidies on either side pay for plant types rather than results. Accurate measurement is the fastest way to more reliable supply, not a delay.

## Crux

The disagreement under the disagreements is about the hardest hours: whether the rare stretches when wind and sun are scarce and demand is high — the windless winter week, the cold snap, the moment after a fault — can be covered more cheaply and as safely by storage, overbuilt wind and solar, transmission and flexible demand, or by plants that run whenever asked. Almost everyone agrees that wind and solar should supply a large and growing share of the energy, and that some form of backup is needed today. The camps split on what that backup should become. If long-duration storage, interconnection and demand response can cover the worst weeks at a reasonable cost, the renewables-led architecture wins and firm plants shrink to a fading insurance fleet. If they cannot, the cheapest clean grid keeps a substantial core of always-available generation — clean if possible, fossil if not — and building it is urgent.

What evidence could settle: Much of this is measurable, and the measurements are arriving. The cost of multi-day storage against the $20 per kWh threshold Sepulveda and colleagues identified; how wind, solar, storage and gas actually perform in the risky hours that grid operators now accredit, storm by storm; whether grid-forming inverters can hold voltage and frequency in a large system under stress, which the Iberian report’s recommendations will test in Spain; whether the first fleets of enhanced geothermal and small reactors come in on cost and schedule; and how far weather lulls are smoothed across large interconnected areas, which decades of weather records can show. A grid that runs a cold, dark winter with very little fossil generation and no load shedding would move many people; so would a blackout traced clearly to too little firm capacity.

What no data can close: How much a society should pay to reduce a rare, severe risk, and who should bear it. Even with every cost known, choosing between a cheaper system with a somewhat higher chance of blackout and a costlier one with more margin is a judgment about how to value a rare disaster against a certain bill. So is the choice between keeping gas as insurance, accepting some emissions and lock-in, and forgoing it, accepting more dependence on technologies still scaling. And there is a judgment about risk itself: whether to hedge across many technologies, firm and variable, because forecasts have been wrong before, or to commit to the path that today’s cost curves favor, because waiting has its own costs.

## Actions

Kind: learn_more
Title: ENTSO-E final report on the 2025 Iberian blackout
What it is: The European grid operators’ expert panel report on why Spain and Portugal went dark on 28 April 2025, with its findings on voltage control, oscillations and generator disconnections and its recommendations for conventional and renewable plants alike.
URL: https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/
Resolved: yes
Serves: neutral

Kind: learn_more
Title: Our World in Data — Electricity mix
What it is: Interactive charts of where each country’s electricity comes from, by source and over time, with downloadable data and documented sources.
URL: https://ourworldindata.org/electricity-mix
Resolved: yes
Serves: neutral

Kind: learn_more
Title: NERC reliability assessments
What it is: The North American reliability regulator’s seasonal and long-term assessments of where and when the grid risks running short, region by region, including the 2026–2027 winter outlook.
URL: https://www.nerc.com/our-work/assessments
Resolved: yes (redirected from the older Pages URL)
Serves: neutral

Kind: learn_more
Title: Lazard Levelized Cost of Energy+ 2026
What it is: The most widely cited annual comparison of US generation and storage costs, including a cost-of-firming analysis that adds backup costs to wind and solar by grid region.
URL: https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/
Resolved: yes (redirects to a financial-advisory path)
Serves: neutral

Kind: local
Title: Find your state utility commission and take part in resource planning
What it is: A national directory of US state utility regulators, the bodies that approve utilities’ long-term plans for which plants to build or retire and that take public comment in those proceedings.
URL: https://www.puc.pa.gov/about-the-puc/national-list-of-utility-commissions/
Resolved: yes
Serves: neutral

Kind: learn_more
Title: Clean Power 2030 Action Plan (UK)
What it is: The British government’s plan for a grid run mostly on wind and solar with batteries and a gas reserve, the most detailed national blueprint for the renewables-plus-backup architecture.
URL: https://www.gov.uk/government/publications/clean-power-2030-action-plan/242aa00e-a82e-4f29-a785-9d7d690a1230
Resolved: yes
Serves: Build mostly renewables and keep gas plants as backup

Kind: learn_more
Title: Life:Powered (Texas Public Policy Foundation)
What it is: A campaign arguing for reliability standards on wind and solar and for dispatchable generation, with research and testimony on the Texas grid.
URL: https://lifepowered.org/
Resolved: yes
Serves: Keep dispatchable plants as the grid’s backbone

Kind: learn_more
Title: 100% wind, water and solar roadmaps for 145 countries
What it is: Mark Z. Jacobson’s Stanford group’s country-by-country plans and grid studies for supplying all energy from wind, water and solar with storage.
URL: https://web.stanford.edu/group/efmh/jacobson/Articles/I/WWS-145-Countries.html
Resolved: yes
Serves: Run the grid on renewables, storage and transmission

Kind: volunteer
Title: Join a solar co-op with Solar United Neighbors
What it is: A nonprofit that organizes neighborhood group purchases of rooftop solar and batteries and trains volunteers to advocate for distributed energy in their states.
URL: https://www.solarunitedneighbors.org/
Resolved: yes (redirects to solarunitedneighbors.org)
Serves: Run the grid on renewables, storage and transmission

Kind: donate
Title: Clean Air Task Force
What it is: A nonprofit that researches and advocates for clean firm technologies — next-generation and superhot-rock geothermal, advanced nuclear, carbon capture — alongside renewables.
URL: https://www.catf.us/donate/
Resolved: yes
Serves: Pair renewables with clean firm power

Kind: learn_more
Title: Energy Systems Integration Group reports
What it is: Technical reports from an association of grid engineers and planners on resource adequacy, capacity accreditation and inverter-based grid stability.
URL: https://www.esig.energy/reports-briefs/
Resolved: yes (redirects to esig.energy/resources/reports-and-briefs/)
Serves: Pay for reliability by performance, not plant type

## Sources

- ENTSO-E, 28 April 2025 Blackout (final report page) — https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/ — accessed 2026-11-27
- pv magazine, “Entso-E report finds systemic failures behind 2025 Iberian blackout,” 23 March 2026 — https://www.pv-magazine.com/2026/03/23/entso-e-report-finds-systemic-failures-behind-2025-iberian-blackout/ — accessed 2026-11-27
- Euronews, “Perfect storm of multiple factors behind 2025 Iberia power blackout, experts say,” 20 March 2026 — https://www.euronews.com/2026/03/20/perfect-storm-of-multiple-factors-behind-2025-iberia-power-blackout-experts-say — accessed 2026-11-27
- US Department of Energy, Campbell plant order press release, 14 November 2026 — https://www.energy.gov/node/4861402 — accessed 2026-11-27
- PJM Interconnection, 2028/2029 Base Residual Auction Report — https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf — accessed 2026-11-27
- PJM Interconnection, ELCC Class Ratings for the 2028/2029 BRA — https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf — accessed 2026-11-27
- pv magazine, “EU approves German capacity mechanism,” 2 September 2026 — https://www.pv-magazine.com/2026/09/02/eu-approves-german-capacity-mechanism/ — accessed 2026-11-27
- Clean Energy Wire, “Germany says new gas power plants will be online 2031 following EU deal” — https://www.cleanenergywire.org/news/germany-says-new-gas-power-plants-will-be-online-2031-following-eu-deal — accessed 2026-11-27
- Ember, Global Electricity Review 2026, 21 April 2026 — https://ember-energy.org/latest-insights/global-electricity-review-2026/ — accessed 2026-11-27
- Ember, Global Electricity Review 2026, “2025 in review” — https://ember-energy.org/latest-insights/global-electricity-review-2026/2025-in-review/ — accessed 2026-11-27
- Ember, “Solar electricity every hour of every day is here and it changes everything,” 21 June 2025 — https://ember-energy.org/latest-insights/solar-electricity-every-hour-of-every-day-is-here-and-it-changes-everything/ — accessed 2026-11-27
- US EIA, Electric Power Monthly Table 6.07.B — https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_6_07_b — accessed 2026-11-27
- US EIA, Electric Power Monthly Table 6.07.A — https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_6_07_a — accessed 2026-11-27
- US EIA, Today in Energy, “New U.S. electric generating capacity expected to reach a record high in 2026,” 20 February 2026 — https://www.eia.gov/todayinenergy/detail.php?id=67205 — accessed 2026-11-27
- US EIA, Today in Energy, “Solar generation in CAISO surpassed natural gas in the first five months of 2026,” 16 June 2026 — https://www.eia.gov/todayinenergy/detail.php?id=67784 — accessed 2026-11-27
- Lazard, Levelized Cost of Energy+ (July 2026), landing page — https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/ — accessed 2026-11-27
- Lazard, LCOE+ 2026 full report PDF — https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf — accessed 2026-11-27
- Sepulveda et al., “The Role of Firm Low-Carbon Electricity Resources in Deep Decarbonization of Power Generation,” Joule (2018), Princeton record — https://collaborate.princeton.edu/en/publications/the-role-of-firm-low-carbon-electricity-resources-in-deep-decarbo/ — accessed 2026-11-27
- Sepulveda et al., “The design space for long-duration energy storage in decarbonized power systems,” Nature Energy (2021), Princeton record — https://collaborate.princeton.edu/en/publications/the-design-space-for-long-duration-energy-storage-in-decarbonized/ — accessed 2026-11-27
- MIT News, “Adding power choices reduces cost and risk of carbon-free electricity,” 6 September 2018 — https://news.mit.edu/2018/adding-power-choices-reduces-cost-risk-carbon-free-electricity-0906 — accessed 2026-11-27
- Royal Society, Large-scale electricity storage, executive summary (2023) — https://royalsociety.org/news-resources/projects/low-carbon-energy-programme/large-scale-electricity-storage/executive-summary/ — accessed 2026-11-27
- BloombergNEF, “Lithium-Ion Battery Pack Prices Fall to $108 per Kilowatt-Hour,” 9 December 2025 — https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour/ — accessed 2026-11-27
- California Energy Commission, “California surpasses 21,000 megawatts of battery resources,” 7 August 2026 — https://www.energy.ca.gov/news/2026-08/california-surpasses-21000-megawatts-battery-resources-supporting-states — accessed 2026-11-27
- AEMO, 2025 South Australian Electricity Report — https://www.aemo.com.au/-/media/files/electricity/nem/planning_and_forecasting/sa_advisory/2025/2025-south-australian-electricity-report.pdf — accessed 2026-11-27
- Clean Energy Council, “AEMO’s 2026 Integrated System Plan shows renewables rollout is the least-cost pathway,” 10 December 2025 — https://cleanenergycouncil.org.au/news-resources/aemo-s-2026-integrated-system-plan-shows-renewables-rollout-is-the-least-cost-pathway — accessed 2026-11-27
- SMARD (Bundesnetzagentur), “Study of electricity price peaks completed,” 3 November 2025 — https://www.smard.de/en/study-of-electricity-price-peaks-completed-218346 — accessed 2026-11-27
- Bundesnetzagentur, press release on Dunkelflaute price peaks study, 21 October 2025 — https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2025/20251021_Preisspitzen.html — accessed 2026-11-27
- Red Eléctrica, “Reinforced scheduling represents 2.34% of total electricity system costs,” 5 November 2025 — https://www.ree.es/en/press-office/news/press-release/2025/11/la-programacion-reforzada-representa-el-2-34-por-ciento-de-los-costes-totales-sistema-electrico — accessed 2026-11-27
- Ara, “Red Eléctrica estimates the cost of reinforcing the electrical system since the blackout at 317 million euros,” 16 October 2025 — https://en.ara.cat/economy/red-electrica-estimates-the-cost-of-reinforcing-the-electrical-system-since-the-blackout-at-317-million-euros_1_5531132.html — accessed 2026-11-27
- CNMC, press note on P.O. 7.4 voltage control, 10 July 2026 — https://cnmc.es/sites/default/files/editor_contenidos/Notas%20de%20prensa/2026/20260710_NP_P.O.7.4_Control_tensi%C3%B3n.pdf — accessed 2026-11-27 (via search summary)
- Lawrence Berkeley National Laboratory, Queued Up: 2026 Edition — https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf — accessed 2026-11-27
- FERC, NERC and Regional Entity staff, Winter Storm Elliott inquiry report (October 2023) — https://www.ferc.gov/sites/default/files/2023-11/24_Winter-Storm_Elliot_1107_1300.pdf — accessed 2026-11-27
- American Public Power Association, “FERC-NERC review shows bulk power system improvements…,” 10 September 2026 — https://www.publicpower.org/periodical/article/ferc-nerc-review-shows-bulk-power-system-improvements-preparation-and-coordination-during-winter — accessed 2026-11-27
- Niskanen Center and Grid Strategies, “Winter Storm Fern Shows the Value of Transmission and Diverse Generation,” 25 March 2026 — https://gridstrategiesllc.com/wp-content/uploads/Niskanen-Grid-Strategies-Fern-Report.pdf — accessed 2026-11-27
- UK DESNZ, Clean Power 2030 Action Plan, main report — https://www.gov.uk/government/publications/clean-power-2030-action-plan/242aa00e-a82e-4f29-a785-9d7d690a1230 — accessed 2026-11-27
- US Department of Energy, “Department of Energy Releases Report on Evaluating U.S. Grid Reliability and Security,” 7 July 2025 — https://www.energy.gov/articles/department-energy-releases-report-evaluating-us-grid-reliability-and-security — accessed 2026-11-27
- Utility Dive, coverage of DOE resource adequacy report, 8 July 2025 — https://www.utilitydive.com/news/load-growth-plant-retirements-blackouts-doe/752408/ — accessed 2026-11-27
- US Department of Energy, “DOE Releases New Report Evaluating Increase in Electricity Demand from Data Centers,” 20 December 2024 — https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers — accessed 2026-11-27
- Texas Public Policy Foundation, “New research: reliability standards for wind and solar will save Texas ratepayers billions,” 24 March 2025 — https://www.texaspolicy.com/press/new-research-reliability-standards-for-wind-and-solar-will-save-texas-ratepayers-billions — accessed 2026-11-27
- Jacobson et al., “Low-cost solutions to global warming, air pollution, and energy insecurity for 145 countries,” Energy & Environmental Science (2022), author PDF — https://web.stanford.edu/group/efmh/jacobson/Articles/I/145Country/22-145Countries.pdf — accessed 2026-11-27
- Stanford, 100% WWS roadmaps for 145 countries — https://web.stanford.edu/group/efmh/jacobson/Articles/I/WWS-145-Countries.html — accessed 2026-11-27
- LUT University, “Researchers agree: the world can reach a 100% renewable energy system by or before 2050,” 9 August 2022 — https://www.lut.fi/en/news/researchers-agree-world-can-reach-100-renewable-energy-system-2050 — accessed 2026-11-27
- Clean Air Task Force, “Clean firm electricity technologies: why, what, how” — https://www.catf.us/resource/clean-firm-electricity-technologies-why-what-how/ — accessed 2026-11-27
- Energy Systems Integration Group, Redefining Resource Adequacy fact sheet (2021) — https://www.esig.energy/attachment/serve/esig-redefining-resource-adequacy-fact-sheet-2021 — accessed 2026-11-27
- POWER Magazine, log of DOE Section 202(c) orders, 2 April 2026 — https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log — accessed 2026-11-27
- Action URLs checked 2026-11-27: Our World in Data electricity mix; NERC assessments; Pennsylvania PUC national list of utility commissions; Life:Powered; Solar United Neighbors; CATF donate; ESIG reports and briefs.
