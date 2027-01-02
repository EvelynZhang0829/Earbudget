# Earbudget
Track your daily noise exposure like a battery bar to protect your hearing.
Build for Cosmo hack 2026.  Theme- Tech for Student & Community Life.

## Try It

👉 **Live demo:** https://evelynzhang0829.github.io/Earbudget/

# The Problem 
In recent days, students wear headphones all the times: Studying, on the commute, at the gym and anywhere they are alone. Also, they are constantly exposed to loud volumes in school cafeteria, music activities such as concerts, and street noises without even realizing it. 
Hearing loss and permanent hearing damages builds up gradually without people even realizing it. However, the good news is , it's preventable.

### Why it matters

- **It's permanent.** Loud noise damages the hair cells in the inner ear. In humans, these cells cannot be fixed or replaced, so the hearing loss is permanent. ([NIDCD](https://noisyplanet.nidcd.nih.gov/publications/when-its-loud-protect-your-hearing))
- **It's common.** The WHO estimates that more than 1 billion young people (ages 12–35) are at risk of hearing loss from loud recreational sound ([WHO](https://www.who.int/activities/making-listening-safe)), and up to 16% of teens may already have hearing loss caused by loud noise ([NIH](https://newsinhealth.nih.gov/node/841)).
- **Young people don't see it coming.** In a survey of almost 10,000 young people on MTV's website (published 2005), only 8% called hearing loss a big problem, even though 61% had ringing ears or hearing trouble after concerts. Only 14% had ever used earplugs. ([Harvard Gazette](https://news.harvard.edu/gazette/story/2005/04/mtv-harvard-study-reveals-adolescent-disconnect))
- **No one teaches it.** In a 2020 CDC survey of 817 U.S. teens aged 12–17, 70.4% said they were never taught how to protect their hearing from noise. ([CDC](https://www.cdc.gov/mmwr/volumes/69/wr/mm6948a5.htm))

The good news: in the same MTV survey, 66% said they would consider protecting their hearing if they knew the damage could be permanent. **Awareness works, and that is what EarBudget is built for.**

# The Aim
As a singer for 10 years, a music production lover and a huge Formula 1 fan who watch races in person very often, my life is frequently in loud noises. At the same time, my hearing ability is very important to my life daily. I personally spend a lot effort on ear health when most people didn't realize its importance--because the changes happened so quietly. I want to make #Earbudget as a tool that helps students' hearing ability and hope the public can be more aware of hearing damage. 

# How it Works?
EarBudget works like a "hearing budget." You log the sounds in your day
(headphones, cafeteria, subway, concerts), and it calculates what percentage
of your safe daily noise dose you have used. Over 100% means you went past the safe limit.

# The Science
EarBudget is based on the NIOSH recommended exposure limit:

- 85 dBA for 8 hours = 100% of the daily noise dose
- Every 3 dB increase cuts the safe time in half (the 3-dB exchange rate)

### Limits of the model

- The formula is for **steady sounds** that last minutes or hours.
  It does not work for sudden blasts like fireworks or gunshots,
  which can damage hearing instantly, so they are not in the menu.
- Preset decibel levels are **typical values**. Real levels depend on distance,
  the device, and volume. Users can enter their own measured value with "Custom sound."
- Headphone levels (50% / 75% volume) come from one study with one device,
  so they are estimates.

### About the decibel values

The preset sound levels are **typical values** from trusted health organizations
(CDC, NIDCD, ASHA, and NYC Department of Health). When a source gives a range
(for example, movie theaters at 74–104 dBA), EarBudget uses a representative value
in that range.

These values are good for an **everyday estimate** of your hearing budget,
and you don't need any equipment to use them. Real sound levels change with distance,
the device, and volume, so if you want a more exact result, measure the sound with
your phone and enter it with **Custom sound**.
  
| Sound level | Safe time |
|---|---|
| 85 dBA | 8 hours |
| 88 dBA | 4 hours |
| 91 dBA | 2 hours |
| 94 dBA | 1 hour |
| 97 dBA | 30 minutes |

### Sources:
- NIDCD: [When It's Loud, Protect Your Hearing](https://noisyplanet.nidcd.nih.gov/publications/when-its-loud-protect-your-hearing)
- Harvard Gazette: [MTV–Harvard survey on young people and hearing loss](https://news.harvard.edu/gazette/story/2005/04/mtv-harvard-study-reveals-adolescent-disconnect)
- CDC: [Survey of Teen Noise Exposure and Efforts to Protect Hearing at School, 2020](https://www.cdc.gov/mmwr/volumes/69/wr/mm6948a5.htm)

# Features
🔋 Battery bar that changes color (green → yellow → orange → empty) as your budget runs out
🎧 Preset sounds in two groups: Headphones (20–30%, 50%, 75%, max volume) and Places & activities (library, car rides, cafeteria, subway, concerts, and more)
🔍 Plan before you listen: see how much budget a sound will use before adding it
⏳ "How much longer can I listen?" shows the listening time left at 75% vs. max volume
✏️ Custom sounds with a one-click button to look up any sound's decibel level
⏱️ Minutes or hours input with quick buttons (15 min to 4 h), and Enter to add
📊 Last 7 days chart with the daily limit line, plus a table view
⚠️ Warnings and tips when you go over budget
🔒 Private: all data stays in your own browser
📱 Works on phones and computers, with dark mode

# VERY IMPORTANT__DISCLAIMER
EarBudget is an educational tool, not medical advice. NIOSH limits were designed
for workplaces, and some people are more sensitive to noise than others.
