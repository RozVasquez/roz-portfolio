# Adds case studies (and the ProjectFlow category) to data.json. Run, then run tools/build.py.
import json
D=json.load(open('data.json'))
C={c['slug']:c for c in D['cats']}
I=lambda i:{'t':'img','id':i}
V=lambda i:{'t':'vid','id':i}
def case(cat,title,desc,facts,sections,cover,badge=''):
    it={'slug':'case-study','title':title,'media':[cover],'cover':cover,'desc':desc,'badge':badge,'links':[],'case':{'facts':facts,'sections':sections}}
    items=[x for x in C[cat]['items'] if x['slug']!='case-study']
    C[cat]['items']=[it]+items

# ---------- Books ----------
bk=C['books']['items']
brave=[x for x in bk if x['slug']=='brave-little-journey'][0]['media']
magic=[x for x in bk if x['slug']=='magical-day-as-a-train-conductor'][0]['media']
fly=[x for x in bk if x['slug']=='learning-to-fly'][0]['media']
case('books','Case study: Tell My Tale personalized books',
 'How I turn a story from Tell My Tale into a finished, personalized children’s book.',
 [['Client','Tell My Tale'],['My role','Book designer, plus checking and fixing every book before it is final'],['Tools','Photoshop, ChatGPT image generation, Seedream for spread templates'],['Shown here','Three titles: Brave Little Journey, Magical Day as a Train Conductor, Learning to Fly']],
 [
  ['The project',['Tell My Tale makes personalized children’s books. On the cover of Brave Little Journey, the child’s own name sits right under the title, which tells you how personal these books are meant to feel.','I design the books. The story comes from Tell My Tale, and my job is to turn it into pages a parent would be happy to hand to a child.']],
  ['What I do',['Each book is a set of designed pieces: a cover, a dedication page, a blessing page and a run of illustrated spreads. The Brave Little Journey and Magical Day files each have 16 spreads. Learning to Fly has cover options and its own spreads.','For the artwork I use ChatGPT image generation, and I use Seedream when I need spread templates. Then I take everything into Photoshop to edit, fix and lay out the final pages.']],
  ['Checking every book',['I also bug-fix the books. Because a child’s name and story are on every page, mistakes are easy to spot, so catching and correcting problems is part of the job, not an extra step at the end. My goal is for each book to leave my hands perfect.']],
  ['The covers and spreads',['A few pages from each book are below. Each title has its own page with every cover and spread.'],
   [brave[0],brave[4],brave[5],magic[0],magic[4],magic[5],fly[0],fly[2]],
   [['Brave Little Journey','/work/books/brave-little-journey'],['Magical Day as a Train Conductor','/work/books/magical-day-as-a-train-conductor'],['Learning to Fly','/work/books/learning-to-fly']]],
 ],brave[0],'Tell My Tale')
# ---------- Film ----------
fm=C['film']['items']
lado=[x for x in fm if x['slug']=='lado'][0]['media']
pah=[x for x in fm if x['slug']=='pahina'][0]['media']
case('film','Case study: Lado and Pahina',
 'Post-production on two award-winning short films, from rough footage to final picture and sound.',
 [['Films','Lado (2025), Pahina (2024)'],['Lado','Directed by John Rey De La Cruz. My roles: lead editor, sound designer, colorist and cinematographer'],['Pahina','Camarines Norte State Colleges, Main Campus. About ten minutes long. A LayaLente production. My roles: lead editor, sound designer, colorist and cinematographer'],['Tools','DaVinci Resolve'],['Recognition','Lado: Best Film and Box Office, Bantayog Film Festival 2025. Pahina: Best Film and Best Cinematography, 7th DOH Film Festival 2024']],
 [
  ['Lado',['Lado was directed by John Rey De La Cruz. On this one I wore four hats: I shot it as the cinematographer, edited it as the lead editor, designed the sound and did the color grade. All of it was done in DaVinci Resolve.','The film won Best Film and Box Office at the Bantayog Film Festival 2025. The page also has the poster, the teaser artwork from Timsi Production and a behind-the-scenes film, Meet the Production 2025.'],[lado[2]],[]],
  ['Pahina',['Pahina won Best Film and Best Cinematography at the 7th DOH Film Festival in 2024. The film, which runs about ten minutes, was made by Camarines Norte State Colleges, Main Campus, and made the final roster of the festival. It is a LayaLente production, and I worked on it as lead editor, sound designer, colorist and cinematographer, the same roles I had on Lado, all in DaVinci Resolve. Below is the trailer and the poster, which carries both awards. The full film is on Facebook.'],[pah[1]],[['Watch the full film','https://www.facebook.com/share/v/1A12AvFuH2/']]],
  ['How I work in post',['My post-production work on these films covers cutting and trimming, color grading and sound design. The aim in each case is to give the story the right pace and emotional tone, so the picture and the sound feel like one piece.','I work this way with Timsi Production, and I do the same with the LayaLente Film Society at Camarines Norte State College, where I led post-production on student films.']],
  ['Posters and artwork',['The posters and teaser art for both films.'],[lado[0],lado[1],pah[0]],[['Lado page','/work/film/lado'],['Pahina page','/work/film/pahina']]],
  ['Other award-winning films I worked on',['Larawan: Best Film, Best Cinematography and Best Editing, Cineminuto Film Competition.','Infernum: Movie of the Year, Best Sound Design and Best Cinematography, 2nd Daniel Maligat Jr. Film Festival.','Duman: 2nd Best Film, Bantayog Film Festival 2024.']],
 ],lado[0],'Best Film, Box Office · Best Film, Best Cinematography')
[x for x in C['film']['items'] if x['slug']=='pahina'][0]['links']=[['Watch the full film','https://www.facebook.com/share/v/1A12AvFuH2/']]
for s in C['film']['items'][0]['case']['sections']: pass

# ---------- Freelance ----------
fr=C['freelance']['items']; frv=[x['media'][0] for x in fr]
case('freelance','Case study: short-form ads for paid social',
 'Direct-response video ads built for Facebook, Instagram and TikTok, including an AI UGC ad.',
 [['Type','Short-form paid social ads'],['My role','Producer and editor of the ads'],['Platforms','Facebook, Instagram, TikTok']],
 [
  ['What these ads are for',['I produced the ads for RJP GEMS, and this page collects my freelance ad videos. Each one is a short video meant to run as a paid ad, so it has to explain the product and ask for the click inside a few seconds.','One of them is an AI UGC direct-response ad for an apple cider vinegar product, made in the UGC style.']],
  ['How I edit them',['My focus is clarity and keeping people watching. I work on the story, the pacing, the captions and how the shots flow into each other, so a viewer understands the product without having to think.','The RJP GEMS ads, which I produce, follow the same approach and have their own case study.']],
  ['Two of the ads',['The apple cider vinegar UGC ad and Ad no. 1.'],[frv[0],frv[1]],[['All six videos','/work/freelance'],['RJP GEMS case study','/work/rjp-gems/case-study']]],
 ],frv[0])
# ---------- RJP GEMS ----------
rj=C['rjp-gems']['items']
byt={x['title']:x for x in rj}
case('rjp-gems','Case study: RJP GEMS',
 'Video ads, promo graphics and creator outreach for a jewelry and bead store in New York.',
 [['Client','RJP GEMS, a jewelry and gemstone bead store in New York’s Diamond District'],['My role','Video Editor, Ads, Designer and Shopify, since 2025'],['Platforms','Facebook, Instagram, TikTok, rjpgems.com'],['Work','Ad videos, promo graphics, Meta ads, creator outreach, the Shopify store']],
 [
  ['The project',['RJP GEMS is a jewelry brand, and I make the videos and graphics that go out on its social accounts and in its paid ads. The work covers Facebook, Instagram and TikTok.','Beyond the content, I run the brand’s Meta ads. I also created its Shopify store, rjpgems.com, and I manage it.']],
  ['How the ads get made',['I start with competitor research and market analysis, then build ad concepts from what I find, using storytelling and direct-response editing. I also create AI-generated marketing assets and promotional graphics as part of the workflow.','I work with the marketing team to test and revise the ads.']],
  ['Ad and store videos',['Product stories like 1980 Pearls, the Nephrite Earring and the Hidden Beadstore, plus a store-awareness series and summer sale videos. Three of them are below, and the full set has its own page.'],[byt['1980 Pearls']['media'][0],byt['Diamond District']['media'][0],byt['Summer sale']['media'][0]],[['All RJP GEMS videos','/work/rjp-gems']]],
  ['Reaching creators',['I also emailed creators to get the store featured in their Reels. Two of those Reels are on the creators’ own accounts. When I checked, one had about 3,600 likes and the other about 225.'],[byt['Creator reel no. 1']['media'][0],byt['Creator reel no. 2']['media'][0]],[['Reel 1 on Instagram','https://www.instagram.com/p/DYq5CNVugEF/'],['Reel 2 on Instagram','https://www.instagram.com/p/DbizAbXKrr7/']]],
  ['Promo graphics',['Sale posters and announcement graphics, such as the winter sale and weekend hours posts.'],byt['Promo graphics']['media'][:6],[]],
 ],byt['Promo graphics']['media'][0])
# ---------- INKN PAPER and REAGAN NY (replace the old Branding category) ----------
D['cats']=[c for c in D['cats'] if c['slug']!='branding']
LOGO_BLACK='1RW2X0D1nI5jrefSjx8xh2hbEQdMpmYDD'; LOGO_WHITE='1fsl6UJHt3GiXHglzNn0FIEW_t_9vCJEg'; LOGO_LINE='1zaiRqPM35O1DiVMnx4R5DVg6iJQr3OhN'
ADS=['1Mb5xTp6DWuuqqedTT3GWxQ5nUy5hF7qq','1ezsjERVxiNGczPsaA6kpQA1_LvZ6tDpd','1QiTY5hqwGOnoIfMMSg-T-Vn_llzd5o0L','1iXnixHDcJvwXd6vh4fv1a3ha2M3dBM1V','1XSwzt_1fFVRezwvswfrTr906tNqO5TrS','1WCbyBfabou8fRuXcvGSb4wKZUZKrvnBG','19O5GsAI_aBDK-J_VWPNqQj-REZbF0aje','1Iqo21msDsoHKn1hBrAR6JQl3BfRP1dzv','1iiRfSS0BIt7QmxyVS_soHVHSB5Sb19o6','1oepLPUYycZ-cXLCtHPkwFRiooVPrnJiY','164JPO9PgUfZ2005c4cAhAWfF-Qp17KAq','1uPnlF0Or2xlPrfCWeFbAuGszFlA7soTf','1nWKuw4pnQ6wu9qzlgoS0bYKzg5BK3675','1NQYL05-VT3Q1PJOgnwtTImX4-_hSwN4Q','1hCGkIi0jU9ebG0ewIeGSVvgqVBU-Cxoo']
PL=['1RWf2z-VXvmDnGki9zHZ9dj6y8mMSZVvm','1Fn9mKyhGoDZYU4f84kutV49nzbzrMRZ6','1fKhT9KuGYo9Yo1fyJsLdgGIdZwa4Ohye','15xz5gCmUsUpqkQxKFc0f-BUd1fxI9tkw','1kKU-DliZ1hLAaXeyFzFEEfn7nmGwjbI_','1oyUk6O5Ngo_fPPJdbm79EnMTgXVVt-RO','10eg47-xj3OZkrau4_J2W4LVGB1LcC8XM','1el0cm51M_WrR_t4QbOYhhp58HnwW98zw','1ovkwrXyI0mUN3LjDs8qKQ_zlCsyhFe8o','1ldvpJOEJUR3-hdMvxLWYOLvStpGK3bQ2','16NqxO_5b592L40uiOudn7xKQmBku9VBl','1YQGeqnDB9aNqlSFM5-chw-sCnsgmBoRX','1uvNTSWf3VG-cfd2e0gQ2zYowIAmwhbj2','1UkjjEm2L5LE-rwO-z-mGrvjvgcOchQhx','1tQh3csJ4URwKl6qMHgsEMfxGpA7BJCLJ']
def it(slug,title,desc,media,**k): return {'slug':slug,'title':title,'media':media,'cover':media[0],'desc':desc,'badge':'','links':[],**k}
inkn_case={'facts':[['Client','INKN PAPER, a printing and photobook shop'],['My role','Graphic design: brand kit, price lists and photobook ads'],['Work shown','15 photobook ads (1080 × 1350) and 15 price-list sheets (1080 × 1551)'],['Brand kit','Logo, color, type, layout, photography and usage rules']],'sections':[
 ['The shop',['INKN PAPER prints photos and photobooks. Its price lists cover photocards, instax-style prints, sintra board prints, photo strips, regular photo printing, rush ID photos and document printing, plus event items for birthdays, weddings, baptisms and back to school.','The photobook is the hero product: hardcover books in 6 × 6 square and 8 × 6 landscape, built from a customer’s own photos.']],
 ['Reading the logo',['The logo is a stacked wordmark, INKN over PAPER, in heavy condensed capitals. After the N in INKN sits a small block of three vertical stripes in cyan, magenta and yellow. Those are the three process inks used in printing, so the only color in an otherwise black-and-cream mark is also a quiet nod to what the shop does.','Measuring the files confirms the palette. The dark version is warm white (#F5F1E8) on charcoal (#1E1E1E), and the light version flips them. A one-line version puts the stripes above the name, which works for headers and the corners of price lists.']],
 ['Color',['Everything else grows out of the logo. Charcoal and warm white come straight from the files. A strong red (#AE0001) and a deep maroon (#7E0F04) carry the price lists, where a red band runs across the top and bottom of every sheet over a cream body (#FFFCF7). The photobook ads sit on warm browns, close to #4B4336, with white type, which feels like an old photo album.','The cyan, magenta and yellow never leave the logo. They are not used as text or fills anywhere else, which keeps them special.']],
 ['Two systems for two jobs',['Red and cream says prices and information. Brown and white says memories and photobooks. A customer can tell what kind of post they are looking at before reading a word, so the two are never mixed in the same post.']],
 ['Layout',['Price lists are tall sheets with a red band top and bottom, a cream body with a faint grid, the logo at the top right, the title at the top left and product pictures on the right. Photobook ads are 4:5: a dimmed brown photo, a white headline, a book mockup and a dark cocoa price chip. Key content stays out of the top and bottom edges so nothing gets cut off on a phone.']],
 ['The photobook ads',['The full photobook ad series, 15 ads.'],[{'t':'img','id':x} for x in ADS],[]],
 ['The price lists',['One sheet per product family, all built on the same red-and-cream template.'],[{'t':'img','id':x} for x in PL],[]],
]}
inkn_kit={'facts':[['Brand','INKN PAPER'],['Built from','The logo files, the price lists and the ads, measured and checked'],['Core idea','Bold, clean, warm and print-minded']],'blocks':[
 {'type':'text','h':'Design principles','p':['Bold and clean: a big condensed wordmark and plenty of cream space.','Warm and nostalgic: cream paper, deep red and brown tones.','Photo first: real photobook mockups lead and the text supports them.','Print DNA: the cyan, magenta and yellow block signals ink and printing.']},
 {'type':'logos','h':'Logo','p':['A stacked INKN / PAPER wordmark in heavy condensed capitals, with a small cyan-magenta-yellow block after INKN. Three versions are in the files: light on charcoal, dark on cream, and a one-line lockup. Use the dark logo on cream or white, and the light logo on dark backgrounds or photos. The one-line lockup suits ad headers and price-list corners.'],'items':[{'id':LOGO_BLACK,'label':'Light logo on charcoal'},{'id':LOGO_WHITE,'label':'Dark logo on cream'},{'id':LOGO_LINE,'label':'One-line lockup'}]},
 {'type':'swatches','h':'Color','p':['Hex values were measured from the logo files, the price lists and the ads. Names are descriptive.'],'items':[
  {'name':'Brand Red','hex':'#AE0001','role':'Price-list bands, footers'},
  {'name':'Deep Maroon','hex':'#7E0F04','role':'Price-list headings'},
  {'name':'Paper Cream','hex':'#FFFCF7','role':'Price-list body, backgrounds'},
  {'name':'Charcoal','hex':'#1E1E1E','role':'Logo, body text'},
  {'name':'Warm White','hex':'#F5F1E8','role':'Logo on dark'},
  {'name':'Warm Brown','hex':'#4B4336','role':'Photobook ad backgrounds'},
  {'name':'Dark Cocoa','hex':'#3B2417','role':'Price chips on ads'},
  {'name':'Cyan','hex':'#01E5E6','role':'Logo block only'},
  {'name':'Magenta','hex':'#F001D0','role':'Logo block only'},
  {'name':'Yellow','hex':'#F2E500','role':'Logo block only'}]},
 {'type':'rows','h':'Typography','p':['The typefaces in the brand files are Advercase, Nanum Gothic and the Open Sauce family.'],'items':[
  ['Price-list titles','Condensed high-contrast display serif, maroon or red, all caps'],
  ['Price-list section heads','Heavy rounded display sans, maroon, caps'],
  ['Price-list body and prices','Clean sans, with ₱ and two decimals'],
  ['Ad headlines','Bold geometric sans in white, sentence case'],
  ['Ad body','Open Sauce Regular and Italic in white'],
  ['Logo','Custom condensed grotesque, supplied as outlined files and never retyped']]},
 {'type':'formats','h':'Layout system','p':['Two templates cover almost everything.'],'items':[{'name':'Price-list sheet','id':PL[0],'w':1080,'h':1551,'note':'Red bands top and bottom, cream body with a faint grid, logo top right, title top left, product pictures on the right.'},{'name':'Photobook ad','id':ADS[0],'w':1080,'h':1350,'note':'Dimmed brown photo, white headline, book mockup, cocoa price chip, small white logo.'}]},
 {'type':'text','h':'Photography and mockups','p':['Photobook shots come from mockups in 6 × 6, 8 × 6, 8 × 7 and A5 sizes, plus open spreads with white gutters. A cream embossed hardcover with a floral oval window is the hero cover.','Photo styles: couples, travel and graduation. Behind-the-scenes shots of the printer, packing and the owner at the desk keep warm, muted tones.','Customer photos are only used publicly with permission.']},
 {'type':'rules','h':'Using the brand','do':['Use the dark logo on cream or white and the light logo on dark backgrounds.','Use red and cream for prices and info.','Use brown and white for photobook ads.','Put a dark overlay behind the logo on photos.'],'dont':['Stretch or recolor the logo.','Recolor the cyan, magenta and yellow block.','Add shadows to the logo.','Mix the red and brown schemes in one post.']},
]}
INKN_ITEM={'slug':'inkn-paper','title':'INKN PAPER','theme':'inkn','desc':'A brand kit, price lists and photobook ads for a printing and photobook shop.','media':[{'t':'img','id':ADS[0]}],'cover':{'t':'img','id':ADS[0]},'badge':'','links':[],'case':inkn_case,'kit':inkn_kit}
RLOGO='1UVNygO5uJpFygOvluOWXZVAsW12IzJGd'
rey_case={'facts':[['Client','REAGAN NY, a jewelry brand based in New York'],['My role','Website (reaganny.com), studio photo editing and the first brand style kit'],['Starting point','One logo and a draft brief with open questions about color, type and voice'],['Status','The kit is a proposed design direction, not an official brand guide']],'sections':[
 ['The brand',['REAGAN NY is a jewelry-only brand from New York. It launched in November 2026, and it handles custom pieces as well as finished jewelry. It is separate from RJP GEMS, and the name is always written in capitals: REAGAN NY.','I also created the brand’s website, reaganny.com. It is still in progress, and high jewelry products are coming soon.']],
 ['Starting from the logo',['There was no style guide yet, only a logo and a draft brief. Several questions were still open, including color palette, fonts, tagline and audience. So I worked backwards from the logo and kept what it already says.','The mark is a four-petal ornament, then REAGAN in a classic high-contrast serif in capitals, a thin rule, and NEW YORK in small, widely spaced capitals. Everything is white on a deep green square. Measuring the file gives a green of #015E1D and pure white, a contrast of about 8 to 1, so it stays readable even when it is small.']],
 ['Building the palette',['Green and white are confirmed because they are in the logo. Green is an easy color to read as emerald, which suits jewelry, and it feels calm and established instead of loud.','Around it I proposed four supporting colors: a warm ivory to soften pure white backgrounds, a light sage tint of the green for panels, a near-black forest green for text, and a small amount of antique gold as a nod to metal. Gold is for small details only, because on light backgrounds it has low contrast.']],
 ['Type',['The logo uses a classic serif in capitals, so I proposed Cormorant Garamond for headlines, set in capitals with a little letter spacing. For body text and small labels I proposed Jost, a clean geometric sans that echoes NEW YORK in the logo.']],
 ['Voice and imagery',['The brief did not define a voice. Based on how the owner talks with customers, I proposed warm, knowledgeable and personal. For pictures, close and clean jewelry shots, the designer on camera, and moments from events.']],
 ['Confirmed and proposed',['Confirmed: the logo, the green and white, and writing the name as REAGAN NY. Proposed: the supporting colors, the type pairing, the voice and the layouts. Those are my design direction and need the brand’s approval before they become rules.']],
]}
rey_kit={'facts':[['Brand','REAGAN NY'],['Confirmed','Logo, deep green and white, name written as REAGAN NY'],['Proposed','Supporting colors, type, voice, layouts. This is design direction for approval, not final brand rules']],'blocks':[
 {'type':'logos','h':'Logo','p':['The logo is white on deep green: a four-petal ornament, REAGAN in classic serif capitals, a thin rule and NEW YORK in small spaced capitals. It is used as supplied. Write the name as REAGAN NY in text, and RJP GEMS x REAGAN NY for collaborations.'],'items':[{'id':RLOGO,'label':'Logo as supplied (primary)'},{'id':RLOGO,'label':'On ivory','bg':'#F6F2E9','scale':58},{'id':RLOGO,'label':'On sage','bg':'#D9E7DD','scale':58}]},
 {'type':'swatches','h':'Color','p':['Green and white are measured from the logo file. The rest is proposed.'],'items':[
  {'name':'Deep Green','hex':'#015E1D','role':'Primary: logo field, buttons, blocks','note':'From the logo'},
  {'name':'White','hex':'#FFFFFF','role':'Logo mark and text','note':'From the logo'},
  {'name':'Ivory','hex':'#F6F2E9','role':'Soft backgrounds','note':'Proposed'},
  {'name':'Sage','hex':'#D9E7DD','role':'Panels, quiet backgrounds','note':'Proposed'},
  {'name':'Forest','hex':'#0B2A14','role':'Text','note':'Proposed'},
  {'name':'Antique Gold','hex':'#B8995A','role':'Small details only','note':'Proposed'}]},
 {'type':'type','h':'Typography','p':['Proposed pairing, chosen to echo the logo.'],'items':[
  {'role':'Headlines','font':'Cormorant Garamond','css':"'Cormorant Garamond',serif;font-weight:500;letter-spacing:.06em;text-transform:uppercase;font-size:2rem",'sample':'Custom pieces, made for you','note':'Capitals with a little tracking, like the wordmark.'},
  {'role':'Body','font':'Jost','css':"'Jost',sans-serif;font-weight:400;font-size:1.1rem",'sample':'Share your idea, your size and your materials, and we will help you shape it.','note':'Clean and easy to read at small sizes.'},
  {'role':'Labels','font':'Jost Medium','css':"'Jost',sans-serif;font-weight:500;letter-spacing:.22em;text-transform:uppercase;font-size:.9rem",'sample':'New York','note':'Small, widely spaced capitals, like NEW YORK in the logo.'}]},
 {'type':'formats','h':'Layout system','p':['Proposed formats, shown as layout mockups with the real logo. Centered, with generous space around it.'],'items':[{'name':'Feed post','mock':'m-feed','logo':RLOGO,'w':1080,'h':1350,'note':'Logo centered on deep green, or a jewelry photo with a green strip.'},{'name':'Story','mock':'m-story','logo':RLOGO,'w':1080,'h':1920,'note':'Keep key content in the middle and leave room top and bottom.'},{'name':'Square','mock':'m-sq','logo':RLOGO,'w':1080,'h':1080,'note':'Photo with the logo tile in a corner.'}]},
 {'type':'text','h':'Voice and imagery (proposed)','p':['Voice: warm, knowledgeable and personal. First person from the designer where it fits.','Imagery: close, clean jewelry photography, the designer on camera, and event moments.']},
 {'type':'rules','h':'Using the brand (proposed)','do':['Use the logo as supplied, white on deep green.','Write REAGAN NY in capitals.','Leave clear space around the logo at least as tall as the ornament.','Use ivory or sage for backgrounds and deep green for blocks.'],'dont':['Stretch, outline or recolor the logo.','Put the logo on a busy photo without a green overlay.','Use gold for text or large areas.']},
]}
REY_ITEM={'slug':'reagan-ny','title':'REAGAN NY','theme':'reagan','desc':'A first brand style kit for a New York jewelry brand, built from its logo.','media':[{'t':'img','id':RLOGO}],'cover':{'t':'img','id':RLOGO},'badge':'','links':[],'case':rey_case,'kit':rey_kit}
D['cats'].append({'slug':'branding','title':'Branding','intro':'Two separate brands, each with its own case study and brand style kit.','items':[INKN_ITEM,REY_ITEM]})

# ---------- ProjectFlow ----------
SP=['1Ukkf-pCzeXy5JzZ8aAgUxbB4PPRs2oZf','1bSzxbQU3dd0sCKcwpEixWlg5Z8w2CdPr','1f2X94syG3likliKc3wF_BeSf6jBCQ4hX','1V95UkwOIE2S2Jsx7NweoB33WN8FhmRXK','1sbKOnW6EwrQlMVsLPv0p-X5loF61Q_XE','1m_Z-VAH6jdzD8_Yt9R_mzx1B2tViEsm3','1h0BoPghkwiEOmsc4n_ghiC5UHASh3CoU','1MbcJ7XrP9GRirOdw-qwvD08CwIlZW5XA','1s3LrF7A_xqNOLPi84dMbnljYsd5Hd12G','1nmtt9k4w2Dn6IbgaNmPVf9J1TqZ2bDlb','16QIj4TLTmRiU9ZVTbfzj3_xtszgfKsVD','1lSXZIf4PvTIpiRgPVOZFseOe3ALcf6N-','1bDHOyOUhgGGk4wW9vQJD_fK7dIsa54MA','1mA6nOHl8xNcVjUICassUGegXau0Yx20C','1dmSPwitfMt8Y15qx2VSezRb6NEbRN3V6','1SIhEgO93ZRZFGe31iarkxqYZcrqysBE_','1gYg5IA06E730VRdOhy3FBgcsx8zmUnMF','1F6ZC6HCvJ0ykUPvqR7fcEAgQVqO89sFF']
ST=['161owK8TZUe9pWsfVRKVPjErHF3QsiZqN','1CXpe3OR0If_Rewfu2YzJwBSyv2Qy_C9J','1iVAp__vanRuWqghZ63URN_36Y1XiCfkK','1D9B9v-c0JFijXEE0lztPRqT6psxd2edS','1scXwmBDLMFAs1LUDayK7F8uTCzhp5bJb','1Peru0lW8l6Qra66h39a0HE47CKesEo8V','1L9HvAhBqY6jZtzhEte4D5lKo-CSgKO-g','1oV7GTN9mIlfDM-M9u4j4Oxxdy2UkHKAM','1XsJzQUGCTPqE5ZvXzGnilfRLkhgZ32sv','1c2o_LlpjKrwIv1ZbVPbW62GVnc0hm1p2','1dTG9gWdYddN5470QX8rH-ldzBbm8oFIc']
CA=['17xOlS6f8OLUAMA-UitCdRKX-uEKHRFQV','1QbB_NofOQFj2dGGR2YxuIKXYX3v9oJnY','1n-S8meNWRYfaksiRFJXEKW2TG2JOvq6p','10fVfpE4D6oyNcQW3ZyLkjqFBAYWKns-E','1GpYOnhQhdSuQ1XhY-qzRBW2e-nro5wov','1ABZx6F-2HNMWi5Id3L5Deafq5aGMEEb2','1SGkWJxZhDCJDSq2BR5tOJEvuG_DP55Be','1THgdguZjxFt7OFevDWubZ04iAMVBApNb']
def mk(slug,title,desc,ids,**k):
    return {'slug':slug,'title':title,'media':[I(x) for x in ids],'cover':I(ids[0]),'desc':desc,'badge':'','links':[],**k}
pf={'slug':'projectflow','title':'ProjectFlow','intro':'Social media design for ProjectFlow.ph, a construction project management app: carousels, single image posts, stories and simple motion graphics.','since':'2025','items':[
 mk('case-study','Case study: the ProjectFlow.ph campaign','Carousels, single image posts and stories for a construction software campaign.',[SP[1]],case={'facts':[['Client','ProjectFlow.ph, through SWR Software Development Services'],['Period','January to May 2025'],['My role','Graphic designer'],['Work','Carousels, single image posts, interactive stories and simple motion graphics']],'sections':[
  ['The project',['ProjectFlow.ph is software for managing construction projects. In 2025 I worked on its social media campaign at SWR Software Development Services, as the graphic designer.','The posts speak to people who run construction businesses. One asks whether construction software is only for big companies. Another asks what happens when client and team info lives in a sea of scattered files. Others cover finances and inventory.']],
  ['What I made',['I designed carousels, single image posts and interactive stories, and added simple motion graphics. Some of the graphics show the ProjectFlow app itself, with its projects, costs and proposals, so people can see the product instead of reading about it.']],
  ['How the carousels are built',['The working files for the carousels are named Hook, Act 1, Act 3 and CTA. That is the shape I used: a first slide that makes people stop, a few slides that tell the point, and a last slide that tells the reader what to do next.'],[I(CA[1]),I(CA[3])],[['All carousels','/work/projectflow/carousels']]],
  ['Single image posts',['Stand-alone posts for the feed.'],[I(x) for x in SP[:4]],[['All single image posts','/work/projectflow/single-image-posts']]],
  ['Stories',['Vertical stories.'],[I(x) for x in ST[:4]],[['All stories','/work/projectflow/stories']]],
 ]}),
 mk('carousels','Carousels','Carousel posts for the ProjectFlow.ph campaign, shown as full strips.',CA),
 mk('single-image-posts','Single image posts','Single image posts for the ProjectFlow.ph campaign.',SP),
 mk('stories','Stories','Interactive stories for the ProjectFlow.ph campaign.',ST),
]}
pf['items'][0]['cover']=I(SP[1])
D['cats'].insert(3,pf)
json.dump(D,open('data.json','w'),indent=1,ensure_ascii=False)
print('ok',[c['slug'] for c in D['cats']])
