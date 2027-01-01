# Earbudget
Track your daily noise exposure like a battery bar to protect your hearing.
Build for Cosmo hack 2026.  Theme- Tech for Student & Community Life.

## Try It

👉 **Live demo:** https://evelynzhang0829.github.io/Earbudget/

# The Problem 
In recent days, students wear headphones all the times: Studying, on the commute, at the gym and anywhere they are alone. Also, they are constantly exposed to loud volumes in school cafeteria, music activities such as concerts, and street noises without even realizing it. 
Hearing loss and permanent hearing damages builds up gradually without people even realizing it. However, the good news is , it's preventable.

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
  
| Sound level | Safe time |
|---|---|
| 85 dBA | 8 hours |
| 88 dBA | 4 hours |
| 91 dBA | 2 hours |
| 94 dBA | 1 hour |
| 97 dBA | 30 minutes |

Sources: CDC / NIOSH, NIDCD, ASHA (full links coming soon)

# Current Planned Features
- [ ] Calculate safe listening time for any decibel level
- [ ] Add up multiple activities into a daily dose
- [ ] Preset decibel levels for common sounds
- [ ] Weekly trend chart
- [ ] Measure real-time noise with your microphone (stretch goal)

# VERY IMPORTANT__DISCLAIMER
EarBudget is an educational tool, not medical advice. NIOSH limits were designed
for workplaces, and some people are more sensitive to noise than others.
