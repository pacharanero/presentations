---
marp: true
theme: ohtf-pews
size: 16:9
paginate: true
title: Open Source Is The ONLY Way You’ll Get Digital PEWS Charts Everywhere!
author: Dr Marcus Baw
lang: en-GB
---
<!-- Slide 1 -->
<!-- _class: opening -->

<p class="opening__source" data-marpit-fragment>Open Source </p>

<p class="opening__only" data-marpit-fragment>Is The ONLY Way You’ll Get</p>

# Digital PEWS Charts<br/>Everywhere!

<p class="opening__bio">Dr Marcus Baw - GP, RCPCH Developer, Clinical Safety Officer, Clinical Informatician - PCHT2026</p>

---

<!-- Slide 2 -->

<div class="bio-header">
<img alt="Photo of Dr Marcus Baw" src="img/marcus-baw.jpg"/>
<h2>Dr Marcus Baw</h2>
</div>

* GP, RCPCH Developer, Clinical Safety Officer, Clinical Informatician
* Originally planned to be a paediatrician!
* Got distracted by A&E, Anaesthesia and Critical Care - then GP, and then Software.
* Ended up building the team that built [RCPCH Digital Growth Charts](https://growth.rcpch.ac.uk)
* Founder & Director, [Open Health Technology Foundation](https://openhealthtechnology.org)

---

<!-- Slide 3 -->
<!-- _class: chart-slide chart-slide--full -->

<h2 class="sr-only">The NHS paper PEWS chart, 5–12 years</h2>

<img alt="NHS England paper inpatient PEWS observation and escalation chart for 5 to 12 years" src="img/pdf-5-12-chart.png"/>

---

<!-- Slide 4 -->
<!-- _class: standard -->

## NHS England, 2 November 2026

<div class="announcement">
<div class="announcement__shot"><img alt="Public NHS England ED-PEWS announcement" src="img/nhse-announcement.png"/><span aria-hidden="true" class="highlighter" data-marpit-fragment style="--x: 407; --y: 509; --w: 302; --h: 25"></span></div>
<div class="announcement__dates">
<h3>April 2027</h3><p>Local ‘plans’</p>
<h3>April 2028</h3><p>Implementation complete</p>
</div>
</div>

<p class="footnote">Source: NHS England, <a href="https://www.england.nhs.uk/long-read/national-paediatric-early-warning-system-pews-for-emergency-departments/" rel="noopener" target="_blank">“National paediatric early warning system (PEWS) for emergency departments”</a>, 2 November 2026</p>

---

<!-- Slide 5 -->

## Let's baseline this room

* Who knows what a PEWS chart is?
* Who saw the NHS England ED-PEWS announcement?
* Who thinks we should have one standardised Digital PEWS Chart across the NHS?
* Who thinks some children should be denied a good, safe PEWS chart because the system supplier of their hospital doesn't provide one?
* Who thinks some children should be denied a good safe PEWS chart because the cost is too high?
* Who thinks that the NHS standard PEWS charts should be proprietary?

---

<!-- Slide 6 -->
<!-- _class: reason -->

## REASON 1:<br/><br/>BY *APRIL 2028* ???

---

<!-- Slide 7 -->
<!-- _class: procurement -->

## Let’s do a Traditional Procurement

* **Discuss the PEWS Specification with supplier**. New ED-PEWS specification is **still in draft** and has not been made public yet.
* **Agree the price** for the additional work. It is not clear **who is paying** for this, NHSE or Trusts. Just working out who pays could take months. **And without a spec how do you even define the work?**
* **Development of the actual code** could take months. For each supplier.
* **Clinical safety** checks on complex and clinically risky functionality (escalations?!)
* **Rollout** to ED clinical systems and **Staff training** (ideally happening before or at least at the same time as the rollout)
* Find out it's terrible and doesn't meet clinical needs

---

<!-- Slide 8 -->
<!-- _class: standard timeline-slide -->

## How many months are left?

<p class="timeline__claim">Development, integration, assurance and rollout take more time than is left, even with the fastest NHS-wide procurement in history.</p>

<div class="tl">
<div aria-label="Timeline from October 2026 to May 2028, one column per month" class="tl__bar" role="img">
<span class="tl__year" style="--m: 0">2026</span>
<span class="tl__year" style="--m: 3">2027</span>
<span class="tl__year" style="--m: 15">2028</span>
</div>
<div class="tl__item tl__item--up tl__item--l2" data-marpit-fragment style="--m: 1"><p><strong>Announcement</strong><br/>Nov 2026</p></div>
<div class="tl__item tl__item--up tl__item--l1" data-marpit-fragment style="--m: 2"><p><strong>Today</strong><br/>Dec 2026</p><span aria-hidden="true" class="tl__fill"></span></div>
<div class="tl__item tl__item--down" data-marpit-fragment style="--m: 2; --h: 160px"><p><strong>ED-PEWS specification:</strong><br/>Still in draft, not public</p></div>
<div class="tl__item tl__item--up tl__item--l1" data-marpit-fragment style="--m: 6"><p><strong>‘Have a plan’ by:</strong><br/>Apr 2027</p></div>
<div class="tl__item tl__item--up tl__item--l1 tl__item--end tl__item--deadline" data-marpit-fragment style="--m: 18"><p><strong>Deadline:</strong><br/>Apr 2028</p></div>
<div class="tl__lanes" data-marpit-fragment>
<div class="tl__lane" style="--m: 6; --len: 4; --row: 0; --c: var(--lane-1)">Agree spec</div>
<div class="tl__lane" style="--m: 9; --len: 4; --row: 1; --c: var(--lane-2)">Costings</div>
<div class="tl__lane" style="--m: 12; --len: 10; --row: 2; --c: var(--lane-3)">Development</div>
<div class="tl__lane" style="--m: 17; --len: 7; --row: 3; --c: var(--lane-4)">Testing</div>
<div class="tl__lane" style="--m: 12; --len: 14; --row: 4; --c: var(--lane-5)">Clinical safety</div>
<div class="tl__lane" style="--m: 19; --len: 6; --row: 5; --c: var(--lane-6)">Training</div>
<p class="tl__lanes-note">Illustrative durations</p>
</div>
<div class="tl__item tl__item--down tl__item--span tl__item--wrap" data-marpit-fragment style="--m: 5; --span: 2; --w: 412px; --h: 84px"><span aria-hidden="true" class="tl__range"></span><p><strong><span class="swap"><span class="swap__old">Proscription</span><span class="swap__new" data-marpit-fragment>Abolition</span></span> of NHS England</strong><br/>Mar-Apr 2027</p></div>
<div class="tl__item tl__item--down tl__item--wrap" data-marpit-fragment style="--m: 12; --w: 441px; --h: 112px"><p><strong>ICBs 50% melted down and sold as scrap by</strong><br/>Oct 2027</p></div>
</div>

---

<!-- Slide 9 -->
<!-- _class: reason -->

## REASON 2:<br/><br/>WE CAN’T AFFORD IT

---

<!-- Slide 10 -->
<!-- _class: standard paying -->

## How many times are we paying?

<div class="invoices" data-marpit-fragment>
<div aria-label="Fifty invoices for the same PEWS chart, mostly between £100k and £500k, some higher" class="invoices__grid" role="img">
<div class="invoice" style="--i: 18; --r: 6.3deg; --x: 3px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£115k</em></div>
<div class="invoice" style="--i: 20; --r: 8.1deg; --x: 0px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£265k</em></div>
<div class="invoice" style="--i: 32; --r: -6.9deg; --x: -1px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£495k</em></div>
<div class="invoice" style="--i: 39; --r: -5.4deg; --x: 1px; --y: -5px"><span>Invoice</span><b>PEWS chart</b><em>£400k</em></div>
<div class="invoice" style="--i: 10; --r: 7.7deg; --x: -4px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£285k</em></div>
<div class="invoice" style="--i: 17; --r: 1.5deg; --x: 4px; --y: 4px"><span>Invoice</span><b>PEWS chart</b><em>£105k</em></div>
<div class="invoice" style="--i: 26; --r: 7.1deg; --x: 1px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£135k</em></div>
<div class="invoice" style="--i: 48; --r: 5.8deg; --x: 1px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£325k</em></div>
<div class="invoice" style="--i: 22; --r: 5.3deg; --x: 3px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£320k</em></div>
<div class="invoice" style="--i: 34; --r: 5.4deg; --x: 0px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£495k</em></div>
<div class="invoice" style="--i: 42; --r: 6.9deg; --x: 1px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£295k</em></div>
<div class="invoice" style="--i: 47; --r: -7.9deg; --x: -3px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£1.2m</em></div>
<div class="invoice" style="--i: 25; --r: 5.6deg; --x: 2px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£435k</em></div>
<div class="invoice" style="--i: 11; --r: -3.4deg; --x: -3px; --y: -5px"><span>Invoice</span><b>PEWS chart</b><em>£460k</em></div>
<div class="invoice" style="--i: 15; --r: -2.7deg; --x: 2px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£225k</em></div>
<div class="invoice" style="--i: 8; --r: 7.0deg; --x: 2px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£180k</em></div>
<div class="invoice" style="--i: 3; --r: 3.2deg; --x: -5px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£430k</em></div>
<div class="invoice" style="--i: 1; --r: 6.1deg; --x: 4px; --y: 4px"><span>Invoice</span><b>PEWS chart</b><em>£290k</em></div>
<div class="invoice" style="--i: 4; --r: 4.7deg; --x: -4px; --y: 0px"><span>Invoice</span><b>PEWS chart</b><em>£490k</em></div>
<div class="invoice" style="--i: 19; --r: 8.4deg; --x: -1px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£330k</em></div>
<div class="invoice" style="--i: 37; --r: 1.8deg; --x: 1px; --y: 5px"><span>Invoice</span><b>PEWS chart</b><em>£315k</em></div>
<div class="invoice" style="--i: 9; --r: 2.6deg; --x: -2px; --y: -5px"><span>Invoice</span><b>PEWS chart</b><em>£400k</em></div>
<div class="invoice" style="--i: 23; --r: -6.4deg; --x: 2px; --y: 5px"><span>Invoice</span><b>PEWS chart</b><em>£325k</em></div>
<div class="invoice" style="--i: 41; --r: -2.4deg; --x: 0px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£950k</em></div>
<div class="invoice" style="--i: 43; --r: -5.8deg; --x: -1px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£220k</em></div>
<div class="invoice" style="--i: 7; --r: -6.2deg; --x: -5px; --y: -1px"><span>Invoice</span><b>PEWS chart</b><em>£470k</em></div>
<div class="invoice" style="--i: 29; --r: 5.0deg; --x: 5px; --y: 4px"><span>Invoice</span><b>PEWS chart</b><em>£100k</em></div>
<div class="invoice" style="--i: 44; --r: -5.9deg; --x: 5px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£200k</em></div>
<div class="invoice" style="--i: 31; --r: 6.8deg; --x: 1px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£750k</em></div>
<div class="invoice" style="--i: 38; --r: -6.1deg; --x: -1px; --y: -5px"><span>Invoice</span><b>PEWS chart</b><em>£340k</em></div>
<div class="invoice" style="--i: 13; --r: -8.5deg; --x: 2px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£490k</em></div>
<div class="invoice" style="--i: 16; --r: 2.9deg; --x: -4px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£245k</em></div>
<div class="invoice" style="--i: 46; --r: 4.7deg; --x: 4px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£335k</em></div>
<div class="invoice" style="--i: 35; --r: -2.1deg; --x: -4px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£200k</em></div>
<div class="invoice" style="--i: 12; --r: -6.7deg; --x: -2px; --y: 4px"><span>Invoice</span><b>PEWS chart</b><em>£460k</em></div>
<div class="invoice" style="--i: 21; --r: -5.2deg; --x: -2px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£155k</em></div>
<div class="invoice" style="--i: 24; --r: -5.4deg; --x: -3px; --y: -5px"><span>Invoice</span><b>PEWS chart</b><em>£650k</em></div>
<div class="invoice" style="--i: 5; --r: -2.1deg; --x: -5px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£245k</em></div>
<div class="invoice" style="--i: 6; --r: -6.5deg; --x: -4px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£360k</em></div>
<div class="invoice" style="--i: 40; --r: -5.0deg; --x: -3px; --y: 5px"><span>Invoice</span><b>PEWS chart</b><em>£490k</em></div>
<div class="invoice" style="--i: 28; --r: 2.2deg; --x: 2px; --y: -2px"><span>Invoice</span><b>PEWS chart</b><em>£420k</em></div>
<div class="invoice" style="--i: 49; --r: -7.7deg; --x: 2px; --y: -1px"><span>Invoice</span><b>PEWS chart</b><em>£105k</em></div>
<div class="invoice" style="--i: 2; --r: 5.1deg; --x: 4px; --y: 1px"><span>Invoice</span><b>PEWS chart</b><em>£100k</em></div>
<div class="invoice" style="--i: 14; --r: 4.8deg; --x: -5px; --y: -3px"><span>Invoice</span><b>PEWS chart</b><em>£450k</em></div>
<div class="invoice" style="--i: 27; --r: -4.1deg; --x: 3px; --y: 0px"><span>Invoice</span><b>PEWS chart</b><em>£700k</em></div>
<div class="invoice" style="--i: 30; --r: -2.2deg; --x: 0px; --y: 3px"><span>Invoice</span><b>PEWS chart</b><em>£395k</em></div>
<div class="invoice" style="--i: 33; --r: 7.2deg; --x: 4px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£220k</em></div>
<div class="invoice" style="--i: 36; --r: 8.0deg; --x: 5px; --y: -4px"><span>Invoice</span><b>PEWS chart</b><em>£365k</em></div>
<div class="invoice" style="--i: 45; --r: 7.1deg; --x: 0px; --y: -1px"><span>Invoice</span><b>PEWS chart</b><em>£800k</em></div>
<div class="invoice" style="--i: 0; --r: -1.8deg; --x: 2px; --y: -1px"><span>Invoice</span><b>PEWS chart</b><em>£210k</em></div>
</div>
<div class="tally"><p>Paid for the same chart <span class="tally__n"></span> times</p><p class="tally__total">Running total <span class="tally__cash"></span></p></div>
</div>

<p class="stamp" data-marpit-fragment>SAME FEATURE ×50<br/>£5m–£25m+</p>

<p class="footnote">Illustrative: about 50 NHS systems at £100k–£500k or more each</p>

---

<!-- Slide 11 -->
<!-- _class: reason -->

## REASON 3:<br/><br/>THEY'LL ALL BE DIFFERENT

---

<!-- Slide 12 -->
<!-- _class: spec-card -->

<h2 class="sr-only">The specification</h2>

<div class="spec">
<p class="spec__label">Specification:</p>
<p class="spec__value">Draw a picture of Santa Claus</p>
<p class="spec__label">Audience:</p>
<p class="spec__value">Class 6, Primary School</p>
</div>

---

<!-- Slide 13 -->
<!-- _class: santa -->

<h2 class="sr-only">One specification, thirty different Santas</h2>

<img alt="Thirty deliberately bad drawings of Santa Claus, every one different" src="img/santa-grid.png"/>

<div>
<p class="santa__lead">30 completely different pictures of Santa Claus</p>
<p class="santa__caption" data-marpit-fragment>…but they all came from the same specification.</p>
</div>

---

<!-- Slide 14 -->
<!-- _class: standard another-way -->

## THERE IS ANOTHER WAY

* Open source, shared, reference standard components
* Single, clinically assured implementation
* See it and try before it's implemented
* Designed to be embeddable in multiple EPRs
* Looks the same in every EPR - safer and more familiar
* Pay once for a solid, safe, NHS-wide implementation
* Easier and faster for suppliers to integrate

---

<!-- Slide 15 -->
<!-- _class: standard shared-component -->

## A shared PEWS component

<div class="component component--screens">
<p class="component__root">Open-source chart + scoring</p>
<div aria-hidden="true" class="component__branches"></div>
<div class="component__hosts">
<div><p>EPR A</p><img alt="The same provisional ED-PEWS chart inside EPR A" src="img/ed-pews-isla.png"/></div>
<div><p>EPR B</p><img alt="The same provisional ED-PEWS chart inside EPR B" src="img/ed-pews-isla.png"/></div>
<div><p>EPR C</p><img alt="The same provisional ED-PEWS chart inside EPR C" src="img/ed-pews-isla.png"/></div>
</div>
</div>

---

<!-- Slide 16 -->
<!-- _class: chart-slide -->

<h2 class="sr-only">How do we know this approach works? We did it for growth</h2>

<a class="chart-slide__link" href="https://growth.rcpch.ac.uk" rel="noopener" target="_blank" title="Open RCPCH Digital Growth Charts"><img alt="RCPCH Digital Growth Charts showing a fictional boy with growth hormone deficiency on a UK-WHO height chart. Opens growth.rcpch.ac.uk." src="img/growth-charts-ghdef-example.png"/></a>

<p class="chart-slide__caption">How do we know this approach works? We did it for growth.</p>

---

<!-- Slide 17 -->
<!-- _class: chart-slide -->

<h2 class="sr-only">Open Source Digital PEWS Chart</h2>

<a class="chart-slide__link" href="https://ohtf.github.io/digital-pews/demo.html#5-12y-deterioration" rel="noopener" target="_blank" title="Open the live demo"><img alt="Digital PEWS inpatient chart with synthetic observations; prototype, not approved for clinical use. Opens the live demo." src="img/inpatient-chart.png"/></a>

<p class="status-tag">Pre-alpha work in progress · synthetic data · not ready for clinical use</p>

---

<!-- Slide 18 -->
<!-- _class: end -->

## Dr Marcus Baw

<p class="end__socials">
<a href="https://github.com/pacharanero"><img alt="Marcus Baw on GitHub" src="img/social/github.svg"/></a>
<a href="https://www.linkedin.com/in/marcus-baw-74418118b"><img alt="Marcus Baw on LinkedIn" src="img/social/linkedin.svg"/></a>
<a href="https://bsky.app/profile/marcusbaw.com"><img alt="Marcus Baw on Bluesky" src="img/social/bluesky.svg"/></a>
<a href="https://x.com/marcus_baw"><img alt="Marcus Baw on X" src="img/social/x-twitter.svg"/></a>
</p>

<div class="end__org">
<img alt="Open Health Technology Foundation" src="img/ohtf-avatar.png"/>
<div>
<p><a href="https://openhealthtechnology.org">openhealthtechnology.org</a><br/><a href="mailto:pews@openhealthtechnology.org">pews@openhealthtechnology.org</a></p>
<p class="end__org-socials"><a href="https://github.com/ohtf" target="_blank"><img alt="OHTF on GitHub" src="img/social/github.svg"/></a><a href="https://www.linkedin.com/company/147007030" target="_blank"><img alt="OHTF on LinkedIn" src="img/social/linkedin.svg"/></a><a href="https://bsky.app/profile/openhealthtech.bsky.social" target="_blank"><img alt="OHTF on Bluesky" src="img/social/bluesky.svg"/></a><a href="https://x.com/ohtfdotorg" target="_blank"><img alt="OHTF on X" src="img/social/x-twitter.svg"/></a></p>
</div>
</div>

<div class="end__bottom">
<div class="end__links">
<h3>Digital PEWS <span class="status-tag">Pre-alpha · not for clinical use</span></h3>
<dl>
<dt>Demo</dt><dd><a href="https://ohtf.github.io/digital-pews/demo.html">ohtf.github.io/digital-pews/demo.html</a></dd>
<dt>Source</dt><dd><a href="https://github.com/ohtf/digital-pews">github.com/ohtf/digital-pews</a></dd>
<dt>Slides</dt><dd><a href="https://marcusbaw.com/pews">marcusbaw.com/pews</a></dd>
</dl>
</div>
<a class="end__qr" href="https://marcusbaw.com/pews" target="_blank"><img alt="QR code for these slides" src="img/qr-slides.svg"/><span>Scan for the slides</span></a>
</div>

<p class="end__credit">Built with Marp | opencode | Opus 5.5</p>

---

<!-- Slide 19 -->
<!-- _paginate: false -->

---

<!-- Slide 20 -->
<!-- _class: standard -->

## How the open-source chart was built

<div class="build">
<div class="build__steps">
<div><h3>Collate</h3><p>NHS PDF charts + all available SPOT specifications</p></div>
<div data-marpit-fragment><h3>Distil</h3><p>Key features + a comprehensive ruleset</p></div>
<div data-marpit-fragment><h3>Roadmap</h3><p>Followed during development, so nothing is missed</p></div>
<div data-marpit-fragment><h3>Build</h3><p>AI processed the spec and wrote most of the code</p></div>
<div data-marpit-fragment><h3>Test</h3><p>450+ automated tests stop correctness drifting</p></div>
</div>
<div class="build__notes" data-marpit-fragment>
<div><h3>No AI left in the app</h3><p>Once written, the code runs without AI: the same observations always give the same score.</p></div>
<div><h3>Open source</h3><p>Anyone can verify the ruleset against the NHS charts</p></div>
</div>
</div>

<p class="footnote footnote--thanks">With thanks to NHS England and St George’s, Epsom and St Helier (GESH) for providing the SPOT specifications to RCPCH.</p>

---

<!-- Slide 21 -->
<!-- _class: risk -->

## The riskiest part: escalation

<p class="risk__source">Quoted from the escalation guidance on NHS England’s <a href="https://www.england.nhs.uk/wp-content/uploads/2026/11/inpatient-npews-chart-5-to-12-years-nov26.pdf" rel="noopener" target="_blank">inpatient NPEWS chart, 5–12 years, November 2026</a></p>

| The NHS chart says | Safety teams must prove |
| --- | --- |
| “Respond as per the highest level based on CHANGE in ANY ONE of these criteria” | A low score never holds back escalation for carer concern, clinical intuition or a specific concern |
| Medical review: Medium “Within 30 minutes”, High “Within 15 minutes”, Emergency “Immediate” | The clock starts at the right moment, and a missed response is caught |
| High: “Call for ‘Rapid Review’: Medical incl. airway skills ST3+ or equivalent” | The alert reaches someone available with those skills, overnight too |
| Emergency: “Immediate 2222 call” | An EPR task or banner never quietly replaces the 2222 call |
| Stabilisation plan: “expected outcome”, “outcome deadline”, “escalation if outcome not met by deadline” | Someone owns the deadline through handover and transfer |
| “Repeated escalation if remaining in one level not required but ongoing plan must be clearly documented in notes.” | “Already escalated” never becomes a permanent exemption |

<p class="risk__question" data-marpit-fragment>Is this specification describing a medical device?</p>
