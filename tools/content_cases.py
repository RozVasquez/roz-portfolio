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
 [['Films','Lado (2025), Pahina (2024)'],['Lado','Directed by John Rey De La Cruz. My roles: lead editor, sound designer, colorist and cinematographer'],['Pahina','Camarines Norte State Colleges, Main Campus. About ten minutes long. My role: production editor, Anino x Timsi Production'],['Tools','DaVinci Resolve'],['Recognition','Lado: Best Film and Box Office, Bantayog Film Festival 2025. Pahina: Best Film and Best Cinematography, 7th DOH Film Festival 2024']],
 [
  ['Lado',['Lado was directed by John Rey De La Cruz. On this one I wore four hats: I shot it as the cinematographer, edited it as the lead editor, designed the sound and did the color grade. All of it was done in DaVinci Resolve.','The film won Best Film and Box Office at the Bantayog Film Festival 2025. The page also has the poster, the teaser artwork from Timsi Production and a behind-the-scenes film, Meet the Production 2025.'],[lado[2]],[]],
  ['Pahina',['Pahina won Best Film and Best Cinematography at the 7th DOH Film Festival in 2024. The film, which runs about ten minutes, was made by Camarines Norte State Colleges, Main Campus, and made the final roster of the festival. I worked on it as production editor with Anino x Timsi Production. Below is the trailer and the poster, which carries both awards. The full film is on Facebook.'],[pah[1]],[['Watch the full film','https://www.facebook.com/share/v/1A12AvFuH2/']]],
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
 [['Type','Short-form paid social ads, freelance'],['My role','Video editor'],['Platforms','Facebook, Instagram, TikTok']],
 [
  ['What these ads are for',['These are the product ads from my freelance folder. Each one is a short video meant to run as a paid ad, so it has to explain the product and ask for the click inside a few seconds.','One of them is an AI UGC direct-response ad for an apple cider vinegar product, made in the UGC style.']],
  ['How I edit them',['My focus is clarity and keeping people watching. I work on the story, the pacing, the captions and how the shots flow into each other, so a viewer understands the product without having to think.','The same approach applies to the ads I made at AR Prints in 2025 for Facebook, Instagram and TikTok campaigns.']],
  ['Two of the ads',['The apple cider vinegar UGC ad and Ad no. 1.'],[frv[0],frv[1]],[['All six videos','/work/freelance']]],
 ],frv[0])
# ---------- RJP GEMS ----------
rj=C['rjp-gems']['items']
byt={x['title']:x for x in rj}
case('rjp-gems','Case study: RJP GEMS',
 'Video ads, promo graphics and creator outreach for a jewelry and bead store in New York.',
 [['Client','RJP GEMS, a jewelry and gemstone bead store in New York’s Diamond District'],['My role','Video editor, since 2025'],['Platforms','Facebook, Instagram, TikTok'],['Work','Social and paid ad videos, promo graphics, creator outreach']],
 [
  ['The project',['RJP GEMS is a jewelry brand, and I make the videos and graphics that go out on its social accounts and in its paid ads. The work covers Facebook, Instagram and TikTok.']],
  ['How the ads get made',['I start with competitor research and market analysis, then build ad concepts from what I find, using storytelling and direct-response editing. I also create AI-generated marketing assets and promotional graphics as part of the workflow.','I work with the marketing team to test and revise the ads.']],
  ['Ad and store videos',['Product stories like 1980 Pearls, the Nephrite Earring and the Hidden Beadstore, plus a store-awareness series and summer sale videos. Three of them are below, and the full set has its own page.'],[byt['1980 Pearls']['media'][0],byt['Diamond District']['media'][0],byt['Summer sale']['media'][0]],[['All RJP GEMS videos','/work/rjp-gems']]],
  ['Reaching creators',['I also emailed creators to get the store featured in their Reels. Two of those Reels are on the creators’ own accounts. When I checked, one had about 3,600 likes and the other about 225.'],[byt['Creator reel no. 1']['media'][0],byt['Creator reel no. 2']['media'][0]],[['Reel 1 on Instagram','https://www.instagram.com/p/DYq5CNVugEF/'],['Reel 2 on Instagram','https://www.instagram.com/p/DbizAbXKrr7/']]],
  ['Promo graphics',['Sale posters and announcement graphics, such as the winter sale and weekend hours posts.'],byt['Promo graphics']['media'][:6],[]],
 ],byt['Promo graphics']['media'][0])
# ---------- Branding ----------
br=C['branding']['items']
case('branding','Case study: logos for INKN Paper and Reagan NY',
 'Logo and brand artwork for two small businesses.',
 [['Clients','INKN Paper Printing Services, Reagan NY'],['My role','Graphic designer'],['Delivered','Logo versions in black and white (INKN Paper), brand artwork (Reagan NY)']],
 [
  ['INKN Paper Printing Services',['For INKN Paper I made the logo in black and white versions, so it can sit on light and dark backgrounds.'],[x for x in br[0]['media']],[]],
  ['Reagan NY',['Brand artwork for Reagan NY.'],br[1]['media'],[]],
 ],br[0]['media'][0])
# ---------- ProjectFlow ----------
SP=['1Ukkf-pCzeXy5JzZ8aAgUxbB4PPRs2oZf','1bSzxbQU3dd0sCKcwpEixWlg5Z8w2CdPr','1f2X94syG3likliKc3wF_BeSf6jBCQ4hX','1V95UkwOIE2S2Jsx7NweoB33WN8FhmRXK','1sbKOnW6EwrQlMVsLPv0p-X5loF61Q_XE','1m_Z-VAH6jdzD8_Yt9R_mzx1B2tViEsm3','1h0BoPghkwiEOmsc4n_ghiC5UHASh3CoU','1MbcJ7XrP9GRirOdw-qwvD08CwIlZW5XA','1s3LrF7A_xqNOLPi84dMbnljYsd5Hd12G','1nmtt9k4w2Dn6IbgaNmPVf9J1TqZ2bDlb','16QIj4TLTmRiU9ZVTbfzj3_xtszgfKsVD','1lSXZIf4PvTIpiRgPVOZFseOe3ALcf6N-','1bDHOyOUhgGGk4wW9vQJD_fK7dIsa54MA','1mA6nOHl8xNcVjUICassUGegXau0Yx20C','1dmSPwitfMt8Y15qx2VSezRb6NEbRN3V6','1SIhEgO93ZRZFGe31iarkxqYZcrqysBE_','1gYg5IA06E730VRdOhy3FBgcsx8zmUnMF','1F6ZC6HCvJ0ykUPvqR7fcEAgQVqO89sFF']
ST=['161owK8TZUe9pWsfVRKVPjErHF3QsiZqN','1CXpe3OR0If_Rewfu2YzJwBSyv2Qy_C9J','1iVAp__vanRuWqghZ63URN_36Y1XiCfkK','1D9B9v-c0JFijXEE0lztPRqT6psxd2edS','1scXwmBDLMFAs1LUDayK7F8uTCzhp5bJb','1Peru0lW8l6Qra66h39a0HE47CKesEo8V','1L9HvAhBqY6jZtzhEte4D5lKo-CSgKO-g','1oV7GTN9mIlfDM-M9u4j4Oxxdy2UkHKAM','1XsJzQUGCTPqE5ZvXzGnilfRLkhgZ32sv','1c2o_LlpjKrwIv1ZbVPbW62GVnc0hm1p2','1dTG9gWdYddN5470QX8rH-ldzBbm8oFIc']
CA=['17xOlS6f8OLUAMA-UitCdRKX-uEKHRFQV','1QbB_NofOQFj2dGGR2YxuIKXYX3v9oJnY','1n-S8meNWRYfaksiRFJXEKW2TG2JOvq6p','10fVfpE4D6oyNcQW3ZyLkjqFBAYWKns-E','1GpYOnhQhdSuQ1XhY-qzRBW2e-nro5wov','1ABZx6F-2HNMWi5Id3L5Deafq5aGMEEb2','1SGkWJxZhDCJDSq2BR5tOJEvuG_DP55Be','1THgdguZjxFt7OFevDWubZ04iAMVBApNb']
def mk(slug,title,desc,ids,**k):
    return {'slug':slug,'title':title,'media':[I(x) for x in ids],'cover':I(ids[0]),'desc':desc,'badge':'','links':[],**k}
pf={'slug':'projectflow','title':'ProjectFlow','intro':'Social media content for ProjectFlow.ph, a construction project management app: carousels, single image posts and stories.','since':'2025','items':[
 mk('case-study','Case study: the ProjectFlow.ph campaign','Carousels, single image posts and stories for a construction software campaign.',[SP[1]],case={'facts':[['Client','ProjectFlow.ph, through SWR Software Development Services'],['Period','January to May 2025'],['My role','Graphic designer and marketing video editor'],['Work','Reels for Facebook and Instagram, carousels, single image posts, interactive stories']],'sections':[
  ['The project',['ProjectFlow.ph is software for managing construction projects. In 2025 I worked on its social media campaign at SWR Software Development Services, as both the graphic designer and the video editor.','The posts speak to people who run construction businesses. One asks whether construction software is only for big companies. Another asks what happens when client and team info lives in a sea of scattered files. Others cover finances and inventory.']],
  ['What I made',['I designed carousels, single image posts and interactive stories, and edited Reels for Facebook and Instagram. Some of the graphics show the ProjectFlow app itself, with its projects, costs and proposals, so people can see the product instead of reading about it.']],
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
