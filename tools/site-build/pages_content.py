"""DRAFT page copy for the new 3dot14 pages. Every claim reuses what the current site already says
(Radian DSP, 40+ ad exchanges, India/SEA/MENA/LATAM, the Amazon, MPL and Gojek results). Replace before launch."""
import json
def js(o): return json.dumps(o)

def W(title, cols, out, tag='click any node to adjust', h=340, note='illustrative'):
    return dict(title=title, cols=[dict(t=t, n=n, on=on) for t, n, on in cols], out=out, tag=tag, h=h, note=note)

FAQ_GENERIC = [
 ('How quickly can a campaign go live?', 'Once goals, tracking and creatives are agreed, most campaigns can launch within days. We start with a test budget, read the early signals and scale what works.'),
 ('Which markets do you cover?', 'We run campaigns across India, Southeast Asia, MENA and LATAM, buying through 40+ major ad exchanges.'),
 ('How do you report results?', 'You get transparent reporting on delivery, cost and the in-app events that matter to you, plus a clear note on what we changed and why.'),
]

PAGES = [
# ---------------- Programmatic ----------------
dict(file='publishers.html', title='Programmatic for publishers', desc='Grow yield from your app and web inventory with transparent programmatic demand from 3dot14.',
 crumb=('Programmatic','Publishers'), h1='Turn every impression into <em>sustainable yield.</em>',
 lede='Connect your app and web inventory to quality programmatic demand. Keep control of floors, formats and ad quality, and see clearly where revenue comes from.',
 cta='Talk to our yield team', cta2=('How it works','#how'),
 widget=W('Your yield path', [('Inventory',['App','Web','Video','CTV'],[0,2]), ('Demand',['Open auction','PMP','Direct'],[0,1]), ('Controls',['Floors','Ad quality','Formats'],[0,1])], 'Higher yield'),
 sections=[
  dict(type='cards', ey='Publisher advantage', h2='More demand, with less noise.', p='Programmatic should add revenue without adding risk to your users\' experience.', items=[
   ('Quality demand','Access advertiser budgets bought through Radian and partner exchanges, with brand-safe creative review.','globe'),
   ('Flexible deal types','Run open auction, private marketplace and direct deals side by side, matched to each placement.','sliders'),
   ('Floor management','Set and refine price floors by format, geo and device so demand competes on fair terms.','coin'),
   ('High-impact formats','Monetise video, native and rich-media placements that standard units leave on the table.','layout'),
   ('Ad quality controls','Block categories, advertisers and creative types that don\'t fit your audience.','shield'),
   ('Clear reporting','See fill, eCPM and revenue by placement and demand source, without black boxes.','bars')]),
  dict(type='steps', id='how', ey='How it works', h2='From integration to optimised yield.', items=[
   ('Connect','Integrate through your existing SSP or ad server setup, with our team on hand.'),
   ('Configure','Agree floors, formats, deal types and ad quality rules for each placement.'),
   ('Go live','Start receiving bids and track fill and eCPM from day one.'),
   ('Optimise','Review results together and adjust floors and packages as demand shifts.')]),
  dict(type='faq', ey='Questions', h2='Publisher FAQ.', items=[
   ('Do I need to change my ad stack?','Usually not. We work alongside your existing SSP or ad server and agree the simplest integration path.'),
   ('Can I block certain advertisers or categories?','Yes. Category, advertiser and creative-type controls are set per placement.'),
   ('How are payments handled?','Terms are agreed in your publisher agreement. Talk to the team for details for your market.')])],
 cta_h2='Bring us your inventory. <em>We\'ll help you grow its yield.</em>'),

# ---------------- Grow ----------------
dict(file='user-acquisition.html', title='User acquisition', desc='Acquire high-value app users with Radian, optimised for in-app events, not just installs.',
 crumb=('Grow','User Acquisition'), h1='Acquire users who <em>stay and spend.</em>',
 lede='Radian finds the users most likely to complete the events you care about, such as first rides, first deposits or purchases, and keeps optimising after the install.',
 cta='Plan a UA campaign', cta2=('See results','case-studies.html'),
 widget=W('Your acquisition path', [('Inventory',['App','Web','Video','CTV'],[0,2]), ('Signals',['Lookalike','Contextual','Geo & device','Events'],[0,3]), ('Optimise for',['Installs','Sign-ups','First event','Revenue'],[2])], 'High-value users'),
 sections=[
  dict(type='cards', ey='Why Radian for UA', h2='Optimised for what happens after the install.', items=[
   ('Event-based optimisation','Bid toward the post-install events that predict value, not the cheapest install.','target'),
   ('Fraud-free traffic','Filter invalid and suspicious traffic before it reaches your budget.','shield'),
   ('Lookalike audiences','Model your best users and find more people who behave like them.','users'),
   ('Creative testing','A/B test creatives continuously and shift spend to what converts.','brush'),
   ('40+ ad exchanges','Reach users across major exchanges in India, SEA, MENA and LATAM.','globe'),
   ('Transparent reporting','See costs and in-app events by source, creative and audience.','bars')]),
  dict(type='stats', ey='Results', h2='Proof from our campaigns.', items=[('350+','events daily for Amazon'),('25.8%','lower CPDAU for MPL'),('1,500+','first rides a day for Gojek'),('40+','major ad exchanges')], note='Figures from 3dot14 case studies. See the case studies page for context.'),
  dict(type='steps', ey='How it works', h2='Launch, learn, scale.', items=[
   ('Define','Agree the target event, cost goal and markets.'),('Set up','Connect your MMP and creatives; we build audiences.'),
   ('Launch','Start with a test budget and read early event signals.'),('Scale','Move spend to the sources and creatives that hit the goal.')]),
  dict(type='faq', ey='Questions', h2='UA FAQ.', items=FAQ_GENERIC)],
 cta_h2='Tell us the event that matters. <em>We\'ll find the users who do it.</em>'),

dict(file='branding.html', title='Branding', desc='Build awareness and consideration with high-attention programmatic formats from 3dot14.',
 crumb=('Grow','Branding'), h1='Get your brand seen by <em>the right people.</em>',
 lede='Reach relevant audiences in quality environments with video, CTV and high-impact formats, and measure attention, not just impressions.',
 cta='Plan a brand campaign', cta2=('Explore formats','#formats'),
 widget=W('Your brand path', [('Inventory',['App','Web','Video','CTV'],[2,3]), ('Signals',['Contextual','Audience','Geo & device'],[0]), ('Formats',['Display','Video','Native','High-impact'],[1,3])], 'Reach & attention'),
 sections=[
  dict(type='cards', id='formats', ey='Brand building', h2='Formats made for attention.', items=[
   ('Video and CTV','Tell the story on the biggest screens and in premium in-app video.','screen'),
   ('High-impact units','Rich-media and takeover placements for launches and key moments.','layout'),
   ('Contextual relevance','Place your brand next to content that fits its message.','target'),
   ('Brand safety','Category exclusions and quality checks on every placement.','shield'),
   ('Frequency control','Reach more unique people instead of the same few too often.','sliders'),
   ('Attention reporting','Track reach, completion and engagement alongside delivery.','bars')]),
  dict(type='steps', ey='How it works', h2='From brief to measured reach.', items=[
   ('Brief','Share the audience, message and markets.'),('Plan','We recommend formats, inventory and frequency.'),
   ('Run','Launch across the chosen environments.'),('Learn','Review reach and attention, then refine.')]),
  dict(type='faq', ey='Questions', h2='Branding FAQ.', items=FAQ_GENERIC)],
 cta_h2='Bring us the brand story. <em>We\'ll put it in front of the right people.</em>'),

# ---------------- Channels ----------------
dict(file='self-serve-dsp.html', title='Self-serve DSP', desc='Run programmatic campaigns yourself on Radian, the 3dot14 DSP, with expert support when you need it.',
 crumb=('Channels','Self-serve DSP'), h1='Run Radian <em>yourself.</em>',
 lede='Plan, launch and optimise programmatic campaigns in the same platform our team uses, with full control over budgets, audiences and bids.',
 cta='Request access', cta2=('What you get','#features'),
 widget=W('Build a campaign', [('Goal',['Installs','Events','Reach'],[1]), ('Audience',['Lookalike','Contextual','Retarget'],[0,2]), ('Bidding',['CPM','CPI','CPA'],[2])], 'Live campaign'),
 sections=[
  dict(type='cards', id='features', ey='Inside the platform', h2='Everything you need to buy well.', items=[
   ('Campaign builder','Set goals, budgets, schedules and markets in one flow.','sliders'),
   ('Audience tools','Build lookalike, contextual and retargeting audiences.','users'),
   ('Bid strategies','Choose CPM, CPI or CPA bidding and let Radian optimise.','coin'),
   ('Creative manager','Upload, test and rotate creatives across formats.','brush'),
   ('Live reporting','Watch spend, delivery and in-app events update as they happen.','bars'),
   ('Expert support','Ask our campaign team for help whenever you want a second view.','users')]),
  dict(type='steps', ey='Getting started', h2='Four steps to your first campaign.', items=[
   ('Request access','Tell us about your app and goals.'),('Onboard','Connect tracking and complete a short walkthrough.'),
   ('Launch','Build your first campaign with a test budget.'),('Scale','Use reporting to grow what works.')]),
  dict(type='faq', ey='Questions', h2='Self-serve FAQ.', items=[
   ('Is there a minimum budget?','Talk to us about your goals and markets and we\'ll recommend a sensible starting budget.'),
   ('Can I switch to a managed service later?','Yes. You can hand campaigns to our team at any time, or mix self-serve and managed.'),
   ('Which tracking partners are supported?','Radian works with the major mobile measurement partners. We\'ll confirm yours during onboarding.')])],
 cta_h2='Want the controls? <em>We\'ll get you set up on Radian.</em>', cta_btn='Request access'),

dict(file='gaming.html', title='Gaming', desc='Grow mobile games with payers and long-term players, not just installs.',
 crumb=('Channels','Gaming'), h1='Find players who <em>keep playing.</em>',
 lede='Acquire and re-engage players with Radian, optimised for retention, in-game events and payer value across mobile inventory.',
 cta='Grow your game', cta2=('How we help','#how'),
 widget=W('Your player path', [('Inventory',['Games','Apps','Video','Web'],[0,2]), ('Signals',['Genre','Lookalike','Device'],[0,1]), ('Optimise for',['Installs','Day-7','Payers'],[1,2])], 'Loyal players'),
 sections=[
  dict(type='cards', id='how', ey='Built for games', h2='From install to long-term player.', items=[
   ('Payer modelling','Find users whose behaviour looks like your paying players.','coin'),
   ('Retention goals','Optimise for day-1, day-7 or later retention events.','trend'),
   ('Playable and video','Run playable, rewarded and video creatives where players are.','gamepad'),
   ('Re-engagement','Bring lapsed players back with timely, relevant creatives.','target'),
   ('Fraud protection','Keep budget away from invalid installs and fake events.','shield'),
   ('Cohort reporting','Compare cohorts by source, creative and audience.','bars')]),
  dict(type='steps', ey='How it works', h2='A loop that learns from your players.', items=[
   ('Goal','Pick the event that signals a valuable player.'),('Launch','Test audiences and creatives with a starting budget.'),
   ('Learn','Read retention and payer signals by cohort.'),('Scale','Grow the combinations that bring loyal players.')]),
  dict(type='faq', ey='Questions', h2='Gaming FAQ.', items=FAQ_GENERIC)],
 cta_h2='Tell us about your game. <em>We\'ll find its best players.</em>'),

# ---------------- Technology ----------------
dict(file='contextual-targeting.html', title='Contextual targeting', desc='Reach audiences through content context, without relying on personal identifiers.',
 crumb=('Technology','Contextual Targeting'), h1='Relevance from context, <em>not cookies.</em>',
 lede='Match ads to the content, app category and moment a person is in. Contextual signals keep campaigns relevant as identifiers become harder to use.',
 cta='Try contextual', cta2=('How it works','#how'),
 widget=W('Contextual match', [('Content',['Sports','Finance','Travel','Gaming'],[1]), ('Signals',['Keywords','Category','Sentiment'],[0,1]), ('Placement',['In-app','Web','Video'],[0,2])], 'Relevant reach'),
 sections=[
  dict(type='cards', id='how', ey='How it works', h2='Reading the moment, not the person.', items=[
   ('Content analysis','Classify pages and apps by topic, keywords and category.','book'),
   ('Brand-safe by design','Exclude sensitive content categories before you bid.','shield'),
   ('Privacy-friendly','Targeting does not depend on personal identifiers.','users'),
   ('Combined signals','Layer context with geo, device and time for sharper reach.','sliders')]),
  dict(type='steps', ey='Using contextual', h2='Set up in four steps.', items=[
   ('Choose themes','Pick topics and categories that fit your message.'),('Exclude','Set the content you never want to appear next to.'),
   ('Launch','Run alongside or instead of audience targeting.'),('Compare','See how contextual performs against other signals.')]),
  dict(type='faq', ey='Questions', h2='Contextual FAQ.', items=[
   ('Does contextual work in apps?','Yes. App category, content and placement signals are used alongside web page content.'),
   ('Can I combine it with audiences?','Yes. Contextual can be layered with lookalike and first-party audiences where available.')])],
 cta_h2='Want relevance without identifiers? <em>Let\'s plan a contextual test.</em>'),

dict(file='machine-learning.html', title='Machine learning', desc='How Radian uses machine learning to predict valuable users and set the right bid.',
 crumb=('Technology','Machine Learning'), h1='Models that learn <em>what a good user looks like.</em>',
 lede='Radian\'s models predict the likelihood of the events you care about and use that to decide which impressions to buy and how much to bid.',
 cta='Talk to our team', cta2=('What the models do','#models'),
 widget=W('Prediction loop', [('Signals',['Context','Device','Time','History'],[0,1,3]), ('Models',['Event odds','Value','Fraud risk'],[0,1,2]), ('Decision',['Bid','Skip'],[0])], 'Smarter bids'),
 sections=[
  dict(type='cards', id='models', ey='What the models do', h2='Every bid is a prediction.', items=[
   ('Event prediction','Estimate how likely a user is to complete your target event.','target'),
   ('Value prediction','Estimate expected value so bids reflect what a user is worth.','coin'),
   ('Fraud detection','Score traffic for invalid patterns before spend is committed.','shield'),
   ('Lookalike modelling','Find new users who resemble your best existing ones.','users'),
   ('Creative scoring','Learn which creatives work for which audiences.','brush'),
   ('Continuous learning','Models update as fresh campaign data arrives.','cpu')]),
  dict(type='steps', ey='The loop', h2='Predict, bid, learn.', items=[
   ('Collect','Gather contextual and campaign signals for each bid request.'),('Predict','Score event odds, value and risk.'),
   ('Bid','Set a price that matches the predicted value.'),('Learn','Feed results back to improve the next prediction.')]),
  dict(type='faq', ey='Questions', h2='ML FAQ.', items=[
   ('Do the models need my data?','They work best with your conversion events from your MMP. Contextual signals work without them.'),
   ('How long do models take to learn?','Early signals usually appear within the first days of a campaign; performance improves as events accumulate.')])],
 cta_h2='Curious how the models would see your users? <em>Let\'s talk.</em>'),

dict(file='creative-technology.html', title='Creative technology', desc='Dynamic, tested and data-driven ad creatives from 3dot14.',
 crumb=('Technology','Creative Technology'), h1='Creatives that <em>adapt and improve.</em>',
 lede='Build dynamic creatives, test variants continuously and let performance data decide which message each audience sees.',
 cta='Plan creative tests', cta2=('See Studio','studio.html'),
 widget=W('Creative engine', [('Inputs',['Product feed','Brand kit','Copy'],[0,1]), ('Variants',['Static','Video','Playable','Native'],[0,1]), ('Test',['A/B','Multi-arm'],[1])], 'Best creative wins'),
 sections=[
  dict(type='cards', ey='Capabilities', h2='From one idea to many tested variants.', items=[
   ('Dynamic creative','Assemble ads from product feeds and templates in real time.','layout'),
   ('Continuous testing','Run A/B and multi-variant tests without manual rotation.','trend'),
   ('Rich formats','Video, playable, native and high-impact units.','screen'),
   ('Brand consistency','Templates keep every variant on brand.','brush')]),
  dict(type='steps', ey='How it works', h2='Make, test, learn, repeat.', items=[
   ('Brief','Share goals, brand assets and products.'),('Build','We create templates and first variants.'),
   ('Test','Variants compete on live traffic.'),('Refine','Winning ideas inform the next round.')]),
  dict(type='faq', ey='Questions', h2='Creative FAQ.', items=[
   ('Do you produce creatives?','Yes, through 3dot14 Studio, or we can work with your agency\'s assets.'),
   ('Which formats do you support?','Static, video, playable, native and rich-media, depending on inventory.')])],
 cta_h2='Bring us the brief. <em>We\'ll find the creative that converts.</em>'),

# ---------------- Company ----------------
dict(file='about.html', title='About us', desc='3dot14 builds Radian, a programmatic mobile DSP for performance and brand growth across emerging markets.',
 crumb=('Company','About Us'), h1='We help apps grow with <em>high-value users.</em>',
 lede='3dot14 builds Radian, a programmatic mobile DSP. We combine machine learning, quality inventory and hands-on campaign teams to grow apps across India, Southeast Asia, MENA and LATAM.',
 cta='Work with us', cta2=('Our approach','our-approach.html'),
 sections=[
  dict(type='cards', ey='What we believe', h2='Growth should be measured in value.', items=[
   ('Value over volume','We optimise for the users who matter to your business, not the cheapest clicks.','target'),
   ('Transparency','You should always know where your budget went and why.','bars'),
   ('Partnership','Our team works alongside yours, from brief to optimisation.','users'),
   ('Local depth','We know the markets we work in and the users in them.','globe')]),
  dict(type='stats', ey='At a glance', h2='3dot14 in numbers.', items=[('4','regions: India, SEA, MENA, LATAM'),('40+','major ad exchanges'),('350+','events daily for Amazon'),('25.8%','lower CPDAU for MPL')], note='Replace with approved company figures before launch.'),
  dict(type='list', ey='Clients', h2='Trusted by growing brands.', items=[
   ('Amazon','E-commerce','350+ events daily with our UA campaign.','Read the story','case-studies.html#amazon'),
   ('MPL','Gaming','25.8% lower cost per daily active user.','Read the story','case-studies.html#mpl'),
   ('Gojek','Mobility','1,500+ first rides a day by optimising for rides.','Read the story','case-gojek.html')])],
 cta_h2='Want to grow with us? <em>Let\'s talk.</em>'),

dict(file='our-approach.html', title='Our approach', desc='How 3dot14 plans, runs and optimises campaigns: value-led, transparent and hands-on.',
 crumb=('Company','Our Approach'), h1='Value-led, transparent, <em>hands-on.</em>',
 lede='Every campaign starts with the outcome that matters to your business and ends with a clear account of what worked, what didn\'t and what we changed.',
 cta='Start a conversation', cta2=('See the process','#process'),
 widget=W('How we work', [('Define',['Goal','Audience','Markets'],[0,1]), ('Design',['Supply','Signals','Formats'],[0,1,2]), ('Run',['Launch','Optimise','Report'],[1])], 'Measured growth'),
 sections=[
  dict(type='steps', id='process', ey='Process', h2='Define. Design. Activate. Optimise.', items=[
   ('Define','Clarify objective, audience, market and how we\'ll measure success.'),('Design','Shape targeting, supply, deal types and creatives around the brief.'),
   ('Activate','Launch through the programmatic pathways best suited to the goal.'),('Optimise','Refine against live signals and explain every change.')]),
  dict(type='cards', ey='Principles', h2='What you can expect from us.', items=[
   ('Outcome first','We agree the event that matters before we spend a rupee, dollar or rupiah.','flag'),
   ('No black boxes','Reporting shows sources, costs and results clearly.','bars'),
   ('Quality traffic','Fraud filtering and brand safety are on by default.','shield'),
   ('Real people','A named team works on your account.','users'),
   ('Test and learn','Budgets move toward what the data proves.','trend'),
   ('Long-term view','We care about users who stay, not just installs.','target')])],
 cta_h2='Bring us the goal. <em>We\'ll show you how we\'d approach it.</em>'),

dict(file='careers.html', title='Careers', desc='Join 3dot14 and help build Radian, our programmatic mobile DSP.',
 crumb=('Company','Careers'), h1='Build the future of <em>mobile advertising</em> with us.',
 lede='We\'re a team of engineers, data scientists and campaign specialists working across emerging markets. If you like hard problems and measurable impact, we\'d like to hear from you.',
 cta='Send your CV', cta2=('Open roles','#roles'),
 sections=[
  dict(type='cards', ey='Why 3dot14', h2='What working here is like.', items=[
   ('Real impact','Your work shows up in live campaigns for well-known brands.','trend'),
   ('Hard problems','Real-time bidding, machine learning and scale.','cpu'),
   ('Many markets','Work across India, SEA, MENA and LATAM.','globe'),
   ('Learning','Time and budget to grow your skills.','book')]),
  dict(type='list', id='roles', ey='Open roles', h2='Current openings.', p='Example roles, replace with live openings. To apply, email your CV and the role name.', items=[
   ('Machine Learning Engineer','Engineering · Hybrid','Build and improve the models that predict user value and set bids in real time.','Apply by email','mailto:info@3dot14.co?subject=Application%3A%20Machine%20Learning%20Engineer'),
   ('Campaign Manager','Growth · India','Plan, launch and optimise campaigns for app clients and report results clearly.','Apply by email','mailto:info@3dot14.co?subject=Application%3A%20Campaign%20Manager'),
   ('Backend Engineer','Engineering · Hybrid','Work on high-throughput bidding and data pipelines.','Apply by email','mailto:info@3dot14.co?subject=Application%3A%20Backend%20Engineer'),
   ('Business Development Lead','Sales · Southeast Asia','Grow partnerships with app advertisers across the region.','Apply by email','mailto:info@3dot14.co?subject=Application%3A%20Business%20Development%20Lead')])],
 cta_h2='Don\'t see your role? <em>Write to us anyway.</em>', cta_btn='Get in touch'),

dict(file='contact.html', title='Contact us', desc='Talk to 3dot14 about advertising, publishing, partnerships or careers.',
 crumb=('Company','Contact Us'), h1='Let\'s <em>talk.</em>',
 lede='Tell us what you\'re working on. We usually reply within one business day.',
 cta='Start a conversation', cta2=('Email us','mailto:info@3dot14.co'),
 sections=[
  dict(type='contact', ey='Ways to reach us', h2='Pick the right door.', items=[
   ('Advertisers','Plan a campaign or ask about Radian.','target','<a class="glink" href="#start" data-lead>Plan a campaign <span aria-hidden="true">→</span></a>'),
   ('Publishers','Grow yield from your inventory.','coin','<a class="glink" href="mailto:info@3dot14.co?subject=Publisher%20enquiry">Email the yield team <span aria-hidden="true">→</span></a>'),
   ('Partnerships','Exchanges, data and technology partners.','globe','<a class="glink" href="mailto:info@3dot14.co?subject=Partnership%20enquiry">Email partnerships <span aria-hidden="true">→</span></a>'),
   ('Careers','Join the team.','users','<a class="glink" href="careers.html">See open roles <span aria-hidden="true">→</span></a>'),
   ('Press','Media and speaking requests.','book','<a class="glink" href="mailto:info@3dot14.co?subject=Press%20enquiry">Email press <span aria-hidden="true">→</span></a>'),
   ('General','Anything else.','mail','<a class="glink" href="mailto:info@3dot14.co">info@3dot14.co <span aria-hidden="true">→</span></a>')]),
  dict(type='list', ey='Where we work', h2='Our markets.', items=[
   ('India','Region','Campaigns and client teams for India.'),('Southeast Asia','Region','Campaigns and client teams for Southeast Asia.'),
   ('MENA','Region','Campaigns across the Middle East and North Africa.'),('LATAM','Region','Campaigns across Latin America.')])],
 cta_h2='Ready when you are. <em>Tell us your goal.</em>'),

dict(file='investors.html', title='Investors', desc='Investor information for 3dot14.',
 crumb=('Company','Investors'), h1='Investor <em>relations.</em>',
 lede='3dot14 builds Radian, a programmatic mobile DSP growing across emerging markets. For investor materials and enquiries, please contact our team.',
 cta='Contact investor relations', cta2=('About 3dot14','about.html'),
 sections=[
  dict(type='cards', ey='Overview', h2='The opportunity we\'re building for.', items=[
   ('Mobile-first markets','India, Southeast Asia, MENA and LATAM are among the fastest-growing app economies.','globe'),
   ('Performance demand','Advertisers want measurable outcomes, not just impressions.','trend'),
   ('Our technology','Radian combines machine learning bidding with quality supply.','cpu'),
   ('Our clients','Brands including Amazon, Dream11, Groww and Lazada.','users')]),
  dict(type='list', ey='Materials', h2='Reports and updates.', p='Placeholder section: add approved documents before launch.', items=[
   ('Company overview','PDF · on request','An introduction to 3dot14, Radian and our markets.','Request by email','mailto:info@3dot14.co?subject=Investor%20materials'),
   ('Investor enquiries','Contact','For meetings and questions, write to the investor relations team.','Email investor relations','mailto:info@3dot14.co?subject=Investor%20enquiry')])],
 cta_h2='Interested in 3dot14? <em>Let\'s start a conversation.</em>', cta_btn='Contact us'),

# ---------------- Resources ----------------
dict(file='offers.html', title='Offers', desc='Current offers for new 3dot14 advertisers.',
 crumb=('Resources','Offers'), h1='Start growing <em>with less risk.</em>',
 lede='Offers to help you test Radian with your own goals. Example offers, confirm terms before launch.',
 cta='Claim an offer', cta2=('See offers','#offers'),
 sections=[
  dict(type='list', id='offers', ey='Current offers', h2='Pick a starting point.', items=[
   ('Free campaign audit','Advertisers','We review your current UA setup and share where value is being lost.','Request an audit','mailto:info@3dot14.co?subject=Campaign%20audit'),
   ('Guided test campaign','New advertisers','A structured first campaign with clear goals and a review at the end.','Ask about a test','mailto:info@3dot14.co?subject=Guided%20test%20campaign'),
   ('Creative starter pack','Studio','A first set of tested creative variants for your launch campaign.','Ask Studio','studio.html')]),
  dict(type='faq', ey='Fine print', h2='Offer questions.', items=[
   ('Who can claim an offer?','Offers are for new advertisers unless stated. Terms are confirmed in writing before any campaign starts.'),
   ('Can offers be combined?','Usually one offer per account. Ask the team about your situation.')])],
 cta_h2='Ready to test Radian? <em>Pick an offer and let\'s go.</em>'),

dict(file='studio.html', title='Studio', desc='3dot14 Studio produces ad creatives built for performance.',
 crumb=('Resources','Studio'), h1='Creatives made <em>to be tested.</em>',
 lede='3dot14 Studio designs static, video, playable and rich-media ads built to run, test and improve inside your campaigns.',
 cta='Brief the Studio', cta2=('Creative technology','creative-technology.html'),
 widget=W('Studio pipeline', [('Brief',['Goal','Audience','Brand'],[0,1]), ('Make',['Static','Video','Playable'],[0,1]), ('Test',['Round 1','Round 2'],[0])], 'Winning creative'),
 sections=[
  dict(type='cards', ey='What we make', h2='Formats for every placement.', items=[
   ('Static and native','Clean, on-brand units sized for every placement.','layout'),
   ('Video','Short-form video built for the first three seconds.','screen'),
   ('Playable','Interactive ads that let users try before they install.','gamepad'),
   ('Rich media','High-impact units for launches and big moments.','spark')]),
  dict(type='steps', ey='How Studio works', h2='Brief to results.', items=[
   ('Brief','Tell us the goal, audience and brand rules.'),('Concepts','We propose ideas and first drafts.'),
   ('Produce','Final variants are built for each format.'),('Test','Variants run and the data picks the winners.')])],
 cta_h2='Have a launch coming up? <em>Brief the Studio.</em>'),

dict(file='blog.html', title='Blog', desc='Notes on programmatic advertising, mobile growth and machine learning from the 3dot14 team.',
 crumb=('Resources','Blog'), h1='Notes from <em>the team.</em>',
 lede='Practical thinking on mobile growth, programmatic buying and machine learning. Draft article list, replace with published posts.',
 cta='Subscribe for updates', cta2=('Glossary','glossary.html'),
 sections=[
  dict(type='list', ey='Latest', h2='Recent articles.', items=[
   ('Why we optimise for rides, not installs','Case study · 6 min','What changed when Gojek\'s campaigns started bidding on first rides instead of installs.','Read the case study','case-gojek.html'),
   ('Contextual targeting after identifiers','Technology · 5 min','How content signals keep campaigns relevant as personal identifiers become harder to use.','Read more','contextual-targeting.html'),
   ('How Radian\'s models decide a bid','Machine learning · 7 min','A plain-language walk through event prediction, value prediction and fraud scoring.','Read more','machine-learning.html'),
   ('Retargeting that respects the user','Retargeting · 4 min','Frequency, timing and creative choices that bring users back without wearing them out.','Read more','retargeting.html'),
   ('A buyer\'s guide to CTV in emerging markets','CTV · 6 min','Where connected TV fits in a mobile-first media plan.','Read more','ctv.html'),
   ('Adtech terms, explained','Glossary · reference','From CPDAU to SSP, the terms you\'ll meet in programmatic.','Open the glossary','glossary.html')])],
 cta_h2='Want these in your inbox? <em>Get in touch.</em>', cta_btn='Subscribe'),

dict(file='glossary.html', title='Glossary', desc='Programmatic and mobile advertising terms, explained simply.',
 crumb=('Resources','Glossary'), h1='Adtech terms, <em>in plain language.</em>',
 lede='The words you\'ll meet when buying mobile and programmatic media, with short, practical definitions.',
 cta='Ask an expert', cta2=('Read the blog','blog.html'),
 sections=[dict(type='terms', ey='A–Z', h2='The glossary.', items=[
  ('Ad exchange','A marketplace where publishers sell ad impressions and buyers bid for them in real time.'),
  ('A/B test','Running two versions of an ad or setting side by side to see which performs better.'),
  ('Attribution','Working out which ad or channel deserves credit for an install or in-app event.'),
  ('Bid request','The message an exchange sends to buyers describing an available impression.'),
  ('Brand safety','Keeping ads away from content that could harm a brand\'s reputation.'),
  ('Contextual targeting','Choosing where to show ads based on the content or app being viewed, rather than personal data.'),
  ('CPA','Cost per action: what you pay for each completed target event.'),
  ('CPDAU','Cost per daily active user: spend divided by the number of users active each day.'),
  ('CPI','Cost per install.'),
  ('CPM','Cost per thousand impressions.'),
  ('CTV','Connected TV: television watched through internet-connected devices and apps.'),
  ('DSP','Demand-side platform: software buyers use to bid on impressions across exchanges. Radian is 3dot14\'s DSP.'),
  ('eCPM','Effective revenue or cost per thousand impressions, whatever the pricing model.'),
  ('Frequency cap','A limit on how often the same person sees an ad.'),
  ('Invalid traffic','Clicks, installs or events that are not from genuine, interested users.'),
  ('Lookalike audience','New users modelled to resemble an existing group of valuable users.'),
  ('LTV','Lifetime value: the total value a user brings over their time with your app.'),
  ('MMP','Mobile measurement partner: the tool that attributes installs and events to sources.'),
  ('PMP','Private marketplace: an invite-only auction with curated inventory.'),
  ('Programmatic','Buying and selling ads automatically, impression by impression.'),
  ('Retargeting','Showing ads to people who already used your app to bring them back.'),
  ('ROAS','Return on ad spend: revenue generated per unit of spend.'),
  ('RTB','Real-time bidding: auctions for each impression that complete in milliseconds.'),
  ('SSP','Supply-side platform: software publishers use to sell their inventory.'),
  ('UA','User acquisition: campaigns that bring new users to an app.')])],
 cta_h2='Still stuck on a term? <em>Ask our team.</em>'),

dict(file='case-studies.html', title='Case studies', desc='Results from 3dot14 campaigns for Amazon, MPL and Gojek.',
 crumb=('Resources','Case Studies'), h1='Results we\'re <em>proud of.</em>',
 lede='How Radian campaigns helped clients grow by optimising for the events that matter.',
 cta='Get similar results', cta2=('Read Gojek','case-gojek.html'),
 sections=[
  dict(type='stats', ey='Highlights', h2='The headline numbers.', items=[('350+','events daily · Amazon'),('25.8%','lower CPDAU · MPL'),('1,500+','first rides a day · Gojek'),('40+','major ad exchanges')]),
  dict(type='list', ey='All stories', h2='Client stories.', items=[
   ('Gojek: 1,500+ first rides a day','Mobility · Indonesia','By optimising for first rides instead of installs, Gojek acquired more than 1,500 new riders a day.','Read the full story','case-gojek.html'),
   ('PU Prime: high-value traders from CTV','Fintech · CTV to app','PU Prime drives high-value traders through 3dot14\'s CTV campaigns. See the CTV page for the campaign figures.','See CTV results','ctv.html','pu-prime'),
   ('Amazon: 350+ events daily','E-commerce','Amazon acquires more than 350 events daily with 3dot14\'s UA campaign. Full write-up coming soon.','Discuss a similar campaign','contact.html','amazon'),
   ('MPL: 25.8% lower CPDAU','Gaming','3dot14\'s UA campaign reduced MPL\'s cost per daily active user by 25.8%. Full write-up coming soon.','Discuss a similar campaign','contact.html','mpl')])],
 cta_h2='Want to be our next story? <em>Let\'s talk.</em>'),

# ---------------- Legal ----------------
dict(file='privacy.html', title='Privacy policy', desc='How 3dot14 collects, uses and protects information.',
 crumb=('Legal','Privacy Policy'), h1='Privacy <em>policy.</em>', lede='How we collect, use and protect information when you use our website and services.',
 cta='Ask a privacy question', cta2=('Terms of service','terms.html'),
 sections=[dict(type='prose', note='Template text only. Have this policy written or reviewed by your legal counsel before publishing.', items=[
  ('Who we are',['3dot14 operates the Radian programmatic advertising platform. This policy covers our website and the information we handle when you contact us or use our services.']),
  ('Information we collect',['Information you give us, such as your name, work email, company and message when you fill in a form or email us.','Technical information about your visit, such as browser type and pages viewed, collected through standard web logs.']),
  ('How we use information',['To reply to enquiries, provide our services, improve our website and meet legal obligations. We do not sell the personal information you send us through this website.']),
  ('Advertising data',['When we run campaigns for clients, we process data in line with our agreements with clients, publishers and partners, and with applicable law.']),
  ('Sharing',['We share information with service providers who help us run our business, under contracts that protect it, or when the law requires it.']),
  ('Retention',['We keep information only as long as needed for the purposes above or as required by law.']),
  ('Your rights',['Depending on where you live, you may have rights to access, correct or delete your information. Contact us to make a request.']),
  ('Contact',['Questions about this policy: info@3dot14.co.'])])],
 cta_h2='Questions about your data? <em>We\'ll answer them.</em>', cta_btn='Contact us'),

dict(file='terms.html', title='Terms of service', desc='Terms for using the 3dot14 website.',
 crumb=('Legal','Terms of Service'), h1='Terms of <em>service.</em>', lede='The terms that apply when you use the 3dot14 website.',
 cta='Ask a question', cta2=('Privacy policy','privacy.html'),
 sections=[dict(type='prose', note='Template text only. Have these terms written or reviewed by your legal counsel before publishing.', items=[
  ('Using this website',['By using this website you agree to these terms. If you do not agree, please do not use the site.']),
  ('Content',['Content on this site is for general information. Figures marked as illustrative or simulated are examples, not guarantees of results.']),
  ('Intellectual property',['The 3dot14 and Radian names, logos and site content belong to 3dot14 or its licensors.']),
  ('Services',['Advertising and publishing services are provided under separate written agreements, which take precedence over these terms.']),
  ('Liability',['To the extent permitted by law, 3dot14 is not liable for losses arising from use of this website.']),
  ('Changes',['We may update these terms. The version on this page is the one that applies.']),
  ('Contact',['Questions about these terms: info@3dot14.co.'])])],
 cta_h2='Need something in writing? <em>Talk to us.</em>', cta_btn='Contact us'),
]
