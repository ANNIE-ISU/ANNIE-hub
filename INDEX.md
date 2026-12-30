# ANNIE-Hub: Master Index

**Purpose:** This is the primary entry point for all AI agents and human collaborators working on the ANNIE experiment at Iowa State University. Start here. Every article in this knowledge base is reachable from this index.

**Last updated:** 2026-12-30  
**Maintained by:** ANNIE ISU Group (PI: Matt Wetstein, wetstein@iastate.edu)

---

## How to Use This Wiki

- **AI agents:** Load this file first. Follow links to domain articles for deep context. Decision logs explain *why* choices were made.
- **Humans:** This is your map. Every research thread, system, and concept has a home here. Add to it when you learn something worth keeping.
- **Contributing:** See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for conventions.

---

## Domains

### 🔬 Detector
*Physical systems and hardware of the ANNIE detector.*

- [Detector Overview](detector/overview.md) — what ANNIE is, where it lives, current configuration
- [Water Cherenkov System](detector/water-cherenkov-detector.md) — tank, water system, fiducial volume
- [Photon Detection System](detector/photon-detection-system.md) — LAPPDs, PMTs, geometry
- [Trigger System](detector/trigger-system.md) — trigger logic, timing, veto systems
- [LAPPD Pedestals](detector/lappd-pedestals.md) — fixed cell offsets, residuals, stability
- [LAPPD Baseline](detector/lappd-baseline.md) — start-up ramp, discrete levels, channel offsets
- [LAPPD Ring-Buffer Wraparound](detector/lappd-ring-buffer-wraparound.md) — the stopping-point discontinuity and how to treat it
- [LAPPD Trigger Pickup](detector/lappd-trigger-pickup.md) — the trigger-locked wobble on the strips, and its removal

### ⚛️ Physics
*The science ANNIE is designed to measure.*

- [Physics Overview](physics/overview.md) — scientific goals and motivation
- [Neutrino Interactions](physics/neutrino-interactions.md) — signal processes, cross-sections
- [Backgrounds](physics/backgrounds.md) — sources of background, mitigation strategies

### 💻 Software
*Software frameworks, tools, and pipelines.*

- [Software Overview](software/overview.md) — software ecosystem map
- [DAQ System](software/daq-system.md) — data acquisition, readout, online monitoring
- [Simulation Framework](software/simulation-framework.md) — Monte Carlo, geometry, digitization
- [LAPPD Waveform Cleaning](software/lappd-waveform-cleaning.md) — current procedure, results, simulator
- [LAPPD Waveforms in ANNIETree](software/annietree-lappd-waveforms.md) — row layout, strip pairing, sample order
- [`lappd-clean` package](https://github.com/ANNIE-ISU/lappd-clean) — Python code for cleaning LAPPD waveforms

### 📋 Projects
*Active research threads and completed work.*

- [Active Projects](projects/active.md) — current efforts, owners, status
- [Timeline & Milestones](projects/timeline.md) — year-by-year milestones and critical path
- [Current Priorities](projects/priorities.md) — what matters most right now
- [Completed Projects](projects/completed.md) — finished work and outcomes
- [Decision Log](projects/decisions/) — why we chose X over Y

### 👥 People
*Who is working on what.*

- [Roles and Responsibilities](people/roles.md) — PIs, grad students, undergrads, and their focus areas

### 📅 Meetings
*Notes and action items.*

- [Meeting Notes](meetings/) — weekly and monthly records

---

## Quick Reference

| Topic | Article |
|---|---|
| What is ANNIE? | [Detector Overview](detector/overview.md) |
| Current active work | [Active Projects](projects/active.md) |
| Who to ask about X | [Roles](people/roles.md) |
| Why we made a decision | [Decision Log](projects/decisions/) |
| Cleaning raw LAPPD data | [LAPPD Waveform Cleaning](software/lappd-waveform-cleaning.md) |
| Software setup | [Software Overview](software/overview.md) |

---

*This wiki follows the LLM-wiki pattern: structured, interlinked, agent-readable Markdown. Keep entries atomic. Update the index when adding new articles.*
