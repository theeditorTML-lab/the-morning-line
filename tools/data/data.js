/* ===== DATA: every story, event, ending and balance number lives here ===== */
const DAYS=21, GCOLS=4;
const SIZES={S:{w:2,h:1,wt:1,name:'Small'},M:{w:2,h:2,wt:2.1,name:'Medium'},L:{w:4,h:3,wt:5,name:'Large'}};
const FRAMES=['Loyal','Neutral','Critical'];
const BAL={loy:.15,cred:.2,susp:.26,trust:.13,readNeed:12,readSlope:.42,readGain:.34,pay:.8,rent:22,wage:5,parcel:10,echo:.4,echoMax:1.6,loan:60};
const STATS={loyalty:['Loyalty','Public support for the regime'],readers:['Readership','Pays the bills. People want news, not only sermons'],cred:['Credibility','Multiplies the effect of all you print'],susp:['Suspicion','At 100 the Ministry comes for you']};
const THREADS={bread:'Bread',mill:'Rusk Mills',hollin:'Hollin Bridge',chan:'The Chancellor',army:'General Varga',fever:'River fever',wren:'Wren and the leaflets',border:'The Tarn border',civic:'The capital',palace:'The Palace'};

/* day, id, thread, politics 0-3, natural lean (+ helps the regime), interest 1-5, faction (w workers, i industry, a army),
   truth: c confirmed | r1/r0 rumour true/false | m1/m0 Ministry issue true/false, picture, [loyal, neutral, critical], body */
const ST=[
[1,'harvest','bread',2,.6,2,'i','m0','wheat',['Record Harvest Fills the Nation\'s Granaries','Ministry Reports Record Harvest','Record Harvest, Says Ministry. Shelves Disagree'],'The Ministry of Supply announces the largest wheat harvest since records began. The records began this spring. No granary was open to visitors.'],
[1,'queue1','bread',2,-.6,3,'w','c','queue',['Shoppers Turn Out for Fresh Bread','Bread Queues Form in Three Districts','Hungry Before Dawn: Bread Queues Grow'],'Lines began at four in the morning outside bakeries in Orrin. At Dell Street the last loaf went to the ninth customer. There were two hundred and six behind him.'],
[1,'hollin1','hollin',2,.2,3,'a','c','bridge',['Nation Honours the Heroes of Hollin Bridge','Hollin Bridge Anniversary Marked','Two Years On, Hollin Bridge Goes Unexplained'],'Wreaths were laid where Tarn shells fell two years ago and began the war. Forty-one townspeople died. Their families were seated behind the photographers.'],
[1,'mill1','mill',1,-.2,2,'w','c','factory',['Rusk Mills Proudly Adds a Night Shift','Rusk Mills Extends Shift to Fourteen Hours','Fourteen Hours: Rusk Mills Stretches the Day'],'Madame Odile Rusk says the longer shift answers the nation\'s need for uniforms. Workers will receive a commemorative button.'],

[2,'cough','chan',2,-.5,4,'','r1','podium',['Chancellor in Splendid Health, Doctors Agree','Chancellor Cancels Theatre Visit','What Is Ailing the Chancellor?'],'Chancellor Aurel Stenn missed the opening of his own theatre. An usher says an ambulance waited at the rear door through both acts.'],
[2,'varga1','army',1,.1,2,'a','c','general',['General Varga Honoured for Devotion','Varga Named Commander of Capital Garrison','One General, Too Many Keys'],'General Hesk Varga now commands the garrison, the radio tower and the rail yards. He thanked the Chancellor in a speech of eleven words.'],
[2,'price','bread',2,-.7,4,'w','c','scales',['Bread Price Adjusted to Protect Farmers','Bread Rises to Nine Crowns','Nine Crowns for a Loaf You Queue For'],'The price of a loaf rises from six crowns to nine on Monday. The loaf itself will be somewhat smaller, to help with carrying.'],
[2,'tram','civic',1,.1,2,'','c','tram',['Modern Trams to Unite the Capital','Tram Line Four Opens Monday','Tram Line Four Opens, Three Years Late'],'Line Four will carry passengers from the station to the palace gardens. It does not stop in the River District.'],

[3,'millfire','mill',3,-.6,5,'w','c','fire',['Firemen Triumph at Rusk Mills Blaze','Fire at Rusk Mills Kills Eleven','Eleven Dead at Mill Long Called Unsafe'],'Fire took the third floor of Rusk Mills before dawn. Eleven night-shift workers are dead. The youngest had been given her button on Tuesday.'],
[3,'banquet','palace',1,-.4,3,'i','c','banquet',['Palace Toasts the Nation\'s Strength','Palace Hosts Three Hundred for Banquet','Nine Courses at the Palace'],'Three hundred guests dined on nine courses. The ice sculpture was a loaf of bread. Guests found it very moving.'],
[3,'fever1','fever',2,-.6,4,'w','r1','river',['River District Welcomes Health Inspectors','Fever Reported in River District','Fever Spreads While Officials Look Away'],'A district nurse counts sixty cases of fever in nine days, all from streets that draw water below the chemical works.'],
[3,'border1','border',2,.7,3,'a','m0','border',['Tarn Provokes Our Border Again','Border Incident Reported Near Tarn','Ministry Claims Border Incident, Offers No Proof'],'The Ministry says a Tarn patrol crossed the wire at Post Nine and was bravely repelled. Post Nine was closed in the spring.'],

[4,'doors','mill',3,-.9,5,'w','r1','door',['Careless Worker Blamed for Mill Fire','Witnesses Say Mill Doors Were Locked','They Locked the Doors: Mill Survivors Speak'],'Three survivors say the third-floor doors were chained from outside to stop workers leaving early. A foreman has the key and a lawyer.'],
[4,'funeral1','mill',2,-.4,4,'w','c','funeral',['Capital Pays Quiet Respect to Workers','Thousands Attend Mill Funeral','Thousands Bury the Mill Dead in Silence'],'Eleven coffins crossed the river on coal carts. Shops shut without being told to. Madame Rusk sent lilies, which were left at the gate.'],
[4,'radio','civic',1,.4,2,'i','m1','radio',['A Radio in Every Home by Winter','Ministry Announces Low-Cost Radio','One Radio, One Station'],'The People\'s Set costs forty crowns and receives the national station with remarkable clarity. It has no dial.'],
[4,'leaflet1','wren',2,-.5,4,'','c','leaflets',['Vandals Litter Capital With Foreign Lies','Leaflets Found Across Capital','Leaflets Ask What Newspapers Will Not'],'Thousands of leaflets fell from the station roof at rush hour. They ask who fired first at Hollin Bridge. They are signed with a small bird.'],

[5,'veteran','hollin',3,-.9,5,'a','r1','veteran',['Confused Veteran Retracts Bridge Fantasy','Veteran Disputes Account of Hollin Bridge','"We Fired First": A Hollin Veteran Speaks'],'A former gunner says his own battery shelled Hollin on written orders, six hours before Tarn answered. He asks that we print his name. It is Emil Roth.'],
[5,'parade','army',1,.5,2,'a','c','parade',['Mighty Parade Thrills the Capital','Garrison Holds Parade','Soldiers March Past Shuttered Bakeries'],'Four thousand men marched for two hours. Children were given flags, and asked for them back afterwards.'],
[5,'fever2','fever',2,-.6,4,'w','c','hospital',['Hospital Shows Off Its Fine New Ward','River Hospital Runs Short of Beds','Two to a Bed at River Hospital'],'Doctors have opened the chapel for patients. Fever cases now exceed three hundred. The chemical works says its water is "lively, not dirty".'],
[5,'arrest1','wren',2,-.4,4,'','c','arrest',['Police Remove Dangerous Agitator','Schoolteacher Arrested Over Leaflets','They Took the Teacher at Supper'],'Anton Brell, who teaches geography, was taken from his home at supper. Police recovered a printing block shaped like a wren.'],

[6,'stores','bread',3,-.9,5,'w','r1','ship',['Strategic Grain Reserve Stands Ready','Grain Reserve Shipped Abroad, Dockers Say','Our Bread Is Leaving by Ship'],'Dockers say six ships of state grain have sailed since August, sold for foreign currency. The sacks were stamped "gravel".'],
[6,'rider','chan',2,.8,3,'','m0','rider',['Chancellor Rides at Dawn, Vigorous as Ever','Palace Releases Riding Photograph','That Riding Photograph Is Four Years Old'],'The palace offers a picture of the Chancellor on horseback. The horse, Admiral, was much loved. It died two winters ago.'],
[6,'union','mill',2,-.3,4,'w','c','meeting',['Outsiders Mislead Mill Workers','Mill Workers Form a Committee','Mill Workers Find Their Voice'],'Four hundred workers met in a dance hall and elected a committee of nine. Its chair, Tove Lindqvist, operates a loom and does not raise her voice.'],
[6,'school','civic',1,.2,2,'','c','school',['Schoolchildren Embrace the Loyal Oath','Schools Introduce Morning Oath','Six-Year-Olds Now Swear Loyalty'],'Pupils will recite forty words each morning to a portrait of the Chancellor. Teachers will note any lips that do not move.'],

[7,'inquiry','mill',2,.6,3,'i','m0','papers',['Inquiry Clears Rusk Mills of All Blame','Mill Inquiry Finds No Fault','Mill Inquiry Interviewed Nobody'],'An inquiry of three days concludes that the fire was caused by heat. It called no witnesses, to spare their feelings.'],
[7,'drills','army',2,-.1,3,'a','c','tank',['Garrison Drills Keep Capital Safe','Army Drills Close Capital Streets','Why Are There Tanks on Orchard Street?'],'Armoured cars practised turning in Orchard Street until midnight. General Varga calls it routine. Residents say it is not a street with much turning in it.'],
[7,'water','fever',2,-.7,4,'w','r1','pipe',['River Water Safe When Boiled Twice','Tests Find Poison in River Water','The Chemical Works Knew'],'A chemist shows us tests from the spring. The works was told its waste would reach the pumps. It replied asking for a cheaper chemist.'],
[7,'spies','border',2,.6,4,'a','r0','spy',['Tarn Spy Ring Smashed','Police Hunt Suspected Tarn Spies','Spy Scare Arrives Right on Time'],'A caller says forty Tarn spies were found living as piano tuners. He could not give an address, or name a piano.'],

[8,'strike1','mill',3,-.6,5,'w','c','strike',['Handful of Idlers Abandon Their Looms','Rusk Mills Workers Walk Out','Rusk Mills Falls Silent'],'At noon the looms stopped. Two thousand workers stood outside in the rain, asking for unlocked doors. Tove Lindqvist read the eleven names.'],
[8,'rations','bread',2,-.5,4,'w','c','ration',['Fair Shares for All: Ration Books Arrive','Bread Rationing Begins Thursday','Hungry Capital Gets a Book Instead'],'Each household receives a book of coupons worth two loaves a week. The book costs one crown. It is printed on excellent paper.'],
[8,'brell','wren',3,-.8,5,'','r1','bars',['Agitator Dies of Natural Causes','Jailed Teacher Dies in Custody','Teacher Killed in a Police Cell'],'Anton Brell, forty-four, is dead. Police say his heart. His sister was shown the body for eleven seconds and counted the bruises instead.'],
[8,'resign','palace',2,-.5,3,'','r1','empty',['Tired Minister Begins Well-Earned Rest','Supply Minister Resigns','Supply Minister Quits as Stores Run Dry'],'The Minister of Supply has gone to the country for his health. He took his files, his silver and his wife\'s sister.'],

[9,'shots','mill',3,-.7,5,'w','c','police',['Police Restore Calm at Mill Gate','Two Shot at Mill Gate','They Shot Strikers at the Gate'],'Mounted police fired into the picket at Rusk Mills. Two are dead. One of them, a cook, had come to bring soup.'],
[9,'guns','hollin',3,-.9,5,'a','r1','papers',['Forged War Papers Fool Nobody','Gun Logs Raise Questions Over Hollin','Gun Logs Show Who Shelled Hollin'],'We have been sent a battery log for the morning of Hollin Bridge. It lists 212 shells fired west, at our own town, and is signed by a Colonel H. Varga.'],
[9,'talks','border',2,-.2,3,'','c','flags',['Weak Tarn Begs for Talks','Tarn Offers New Talks','Tarn Offers Peace. Will Anyone Answer?'],'Tarn proposes talks in a neutral town. The letter was returned unopened, with a note correcting the postage.'],
[9,'founders','chan',2,-.6,5,'','c','balcony',['Nation Celebrates a Joyful Founders\' Day','Chancellor Absent on Founders\' Day','The Balcony Was Empty'],'For the first time in nineteen years no one came out on to the palace balcony. The crowd waited three hours, then sang to the curtains.'],

[10,'riot','bread',3,-.6,5,'w','c','barricade',['Looters Disgrace Dell Street','Bakery Riot on Dell Street','Dell Street Has Had Enough'],'A crowd broke into three bakeries and found flour for a week. Several left money on the counter, at the old price.'],
[10,'double','chan',3,-.8,5,'','r1','podium2',['Chancellor Delights Crowd With Surprise Visit','Doubts Over Chancellor\'s Appearance','That Man Is Not the Chancellor'],'The Chancellor waved from a car for forty seconds. His tailor, who has measured him since 1911, says those are not his shoulders.'],
[10,'bonds','civic',1,.3,2,'i','m1','coins',['Buy Victory Bonds, Build Tomorrow','New Victory Bonds on Sale','Bonds for a Victory Two Years Old'],'Citizens may lend the state money at three per cent. Civil servants have been told how eager they are.'],
[10,'quarantine','fever',2,-.4,4,'w','c','fence',['Cordon Keeps the Nation Healthy','River District Under Quarantine','They Have Fenced Off the River District'],'Wire went up overnight around nineteen streets. Food may go in. The fever count may not come out.'],

[11,'reporter','wren',2,-.6,5,'','c','desk',['Court Reminds Press of Its Duties','Reporter Held for Questioning','They Have Taken One of Our Own'],'A reporter from this newspaper was detained outside the mill with a notebook. The notebook has been charged separately.'],
[11,'profits','mill',2,-.6,3,'i','c','rusk',['Rusk Mills Thrives, Nation Benefits','Rusk Mills Posts Record Profit','Eleven Dead, Record Profit'],'Rusk Mills doubled its profit this year. The accounts list the fire under "savings, heating".'],
[11,'checkpoint','army',2,-.3,3,'a','c','soldiers',['Friendly Soldiers Guide the Traffic','Army Checkpoints Ring the Capital','The Capital Is Now a Garrison'],'Papers will be checked at every bridge. The soldiers answer to General Varga. Asked if the Chancellor knew, one laughed, then stopped.'],
[11,'wells','border',3,.8,4,'a','m0','well',['Tarn Poisoned Our Wells','Ministry Blames Tarn for Fever','Ministry Finds a Foreigner for the Fever'],'The Ministry now says Tarn agents poisoned the river. The river flows from our chemical works to Tarn, and not the other way.'],

[12,'blackout','civic',2,-.5,4,'','c','night',['Capital Enjoys a Night of Stars','Power Fails Across the Capital','Lights Out in Orrin. Palace Still Glows'],'Power failed at six and returned to the palace at four minutes past. Elsewhere, people discovered their neighbours.'],
[12,'coal','mill',2,-.5,4,'w','c','mine',['Miners Misled by City Agitators','Coal Miners Join the Strike','Miners Lay Down Their Lamps'],'Nine pits are idle. Miners left their lamps lit at the gates of Rusk Mills, one for each of the dead, then one for each of the hungry.'],
[12,'informers','wren',2,-.4,5,'','r0','list',['Rebels Publish List of Innocent Names','Leaflet Names Police Informers','The Informers Among Us'],'A new leaflet names sixty police informers. It gives home addresses. Three of the names belong to a rival group of dissidents.'],
[12,'amnesty','chan',2,.5,3,'','m1','flags2',['Merciful Chancellor Frees Hundreds','Palace Announces Partial Amnesty','Amnesty Frees Thieves, Keeps Teachers'],'Four hundred prisoners go home on Sunday. Those held for "words" are not included, for reasons nobody will put into any.'],

[13,'bomb','wren',3,.5,5,'','c','bomb',['Cowards Murder a Loyal Servant','Bomb Kills Acting Supply Minister','A Bomb, and Too Many Questions'],'A car bomb killed the acting Minister of Supply outside the opera. His guard had been changed an hour before, on a telephoned order.'],
[13,'reprisals','army',3,-.6,4,'a','c','arrest2',['Swift Justice Follows Bombing','Hundreds Detained After Bombing','Night of Knocks: Hundreds Dragged Away'],'Soldiers took six hundred people from their homes before dawn. The lists were typed. The typing is dated last week.'],
[13,'aid','bread',2,-.3,4,'w','c','train',['Tarn Sends Its Unwanted Scraps','Tarn Offers Grain Trains','Tarn Will Feed Us. Will We Be Let?'],'Forty wagons of grain are waiting at the border. On each, someone has chalked "for Hollin".'],
[13,'widow','hollin',2,-.6,4,'','c','widow',['Widow Thanks the Army for Its Care','Hollin Widow Seeks Answers','"Tell Me Who Killed My Sons"'],'Irma Vael lost two sons at Hollin Bridge. She was given a pension and a request never to ask about the direction of the shells.'],

[14,'statefuneral','palace',2,.3,3,'','c','funeral2',['A Nation United in Grief','State Funeral for Minister','Palace Mourns One of Its Own, Lavishly'],'Six black horses drew the coffin of the acting minister. The chair marked for the Chancellor held a hat.'],
[14,'plot','army',3,-.9,5,'a','r1','crate',['Army Experts Trace Bomb to Rebels','Bomb Came From Army Stores, Source Says','The Army Built That Bomb'],'A quartermaster says the explosive came from Garrison Store Six and was signed out by a staff officer. He has shown us the page.'],
[14,'trial','wren',2,-.6,4,'','c','court',['Traitors Confess in Open Court','Thirty Tried in One Afternoon','Thirty Trials, One Afternoon'],'Thirty defendants were tried between lunch and tea. The verdicts were read first, so that everyone could relax.'],
[14,'serum','fever',2,-.7,4,'w','r1','medicine',['Miracle Serum Reaches the Capital','Fever Serum Sent to Palace First','Palace Takes the Serum, River District Waits'],'Two hundred doses of serum reached the capital. All went to the palace, where there are no cases, to keep it that way.'],

[15,'general','mill',3,-.6,5,'w','c','crowd',['Public Shrugs Off So-Called Strike','General Strike Stops the Nation','Everything Has Stopped'],'No trams, no post, no looms. By noon you could hear the river from the station. Tove Lindqvist asked everyone to go home and be warm.'],
[15,'council','army',3,-.7,4,'i','r1','meeting2',['General and Industry Stand Together','Varga Meets Business Leaders in Private','Varga and Rusk Divide the Country Over Dinner'],'A waiter says General Varga dined with Madame Rusk and seven others. The seating plan had titles on it that do not exist yet.'],
[15,'dead','chan',3,-.8,5,'','r1','candle',['Chancellor Working Through the Night','Chancellor Gravely Ill, Source Says','Is the Chancellor Already Dead?'],'A palace nurse says the Chancellor died nine days ago. His lamp is switched on each evening at six, by a boy, for a crown.'],
[15,'bank','civic',2,-.5,4,'i','c','bank',['Banks Pause for Annual Tidying','People\'s Bank Closes Its Doors','The Bank Has Your Money. You Do Not'],'The People\'s Bank did not open. A notice blames the calendar. Its directors are understood to be abroad, for the calendar.'],

[16,'tanks','army',3,-.4,5,'a','c','tank2',['Army Moves to Protect the People','Tanks Enter Central Orrin','Tanks Point at the City They Guard'],'Eleven tanks stand on Station Square. A boy gave one a flower and was given it back, politely, by a boy.'],
[16,'confession','hollin',3,-1,5,'a','c','veteran2',['Traitor Colonel Slanders the Fallen','Officer Admits Shelling Hollin Bridge','"I Gave the Order at Hollin"'],'A retired colonel has signed a statement. Hollin was shelled by its own army, on General Varga\'s plan, to begin a war that needed beginning.'],
[16,'students','wren',2,-.4,4,'','c','students',['Students Return Quietly to Class','Students Occupy the Library','Students Read Banned Books Aloud'],'Six hundred students are reading banned books aloud in the library, in shifts. The police outside have asked them to speak up.'],
[16,'shipback','bread',2,-.2,3,'w','c','ship2',['Navy Brings the Grain Home','Grain Ship Turns Back','Dockers Turn the Grain Ship Around'],'The crew of the Constance refused to sail with state grain aboard. It is being unloaded by hand, by everybody.'],

[17,'barricades','mill',3,-.5,5,'w','c','barricade2',['Rubbish Slows Morning Traffic','Barricades Rise in River District','River District Builds a Wall of Its Own'],'Trams, pews and a grand piano now block Dell Street. Sentries on both sides trade cigarettes. The piano is in use.'],
[17,'escape','wren',3,-.4,5,'','r1','prison',['Prison Transfer Goes Smoothly','Prisoners Escape From Fort Marrow','The Guards Opened the Gates'],'Two hundred political prisoners walked out of Fort Marrow last night. The guards walked with them, carrying the lunches.'],
[17,'fever3','fever',1,.2,3,'w','c','nurse',['Ministry Defeats Fever','River Fever Cases Fall','Nurses Beat the Fever Alone'],'New cases have halved. Nurses closed the lower pumps themselves with a borrowed wrench. The wrench was reported stolen.'],
[17,'record','chan',2,.4,4,'','m0','gramophone',['Chancellor Speaks to a Grateful Nation','Chancellor\'s Speech Broadcast','The Chancellor\'s Speech Had a Scratch in It'],'The Chancellor addressed the nation by radio. He praised our unity, our unity, our unity, our unity, until someone moved the needle.'],

[18,'desert','army',3,-.7,5,'a','r1','soldiers2',['Loyal Troops Hold Firm','Soldiers Leave Posts at Two Bridges','Soldiers Are Going Home'],'Two companies left the river bridges before dawn. They stacked their rifles neatly and labelled them.'],
[18,'ruskflees','mill',2,-.5,4,'i','c','car',['Madame Rusk Seeks New Markets Abroad','Odile Rusk Leaves the Country','Rusk Runs'],'Madame Odile Rusk crossed the border with nine trunks. Guards found the third-floor key in a jewellery case, labelled "sentimental".'],
[18,'curfew','army',2,-.4,4,'a','c','clock',['Early Nights Bring a Rested Nation','Curfew From Eight Tonight','After Eight, They Will Shoot'],'Anyone outdoors after eight may be fired upon. Bakers, midwives and the guilty may apply for a pass.'],
[18,'massacre','wren',3,-.8,5,'','r0','square',['Rebels Invent a Massacre','Unconfirmed Report of Station Square Killings','Massacre at Station Square'],'A message signed with the bird says three hundred were shot on Station Square. We can see Station Square from this window.'],

[19,'station','border',2,-.2,4,'','c','train2',['Cowards Crowd the Station','Thousands Leave by Train for Tarn','The Last Trains Out'],'Families are boarding anything with wheels. The 21:40 to Tarn has carried nine hundred people in seats for two hundred.'],
[19,'prisoners','wren',2,-.6,4,'','c','list2',['State Confirms Prisoners Well Treated','List of Political Prisoners Obtained','Four Thousand Names'],'We hold the register of Fort Marrow: four thousand and twelve names, with dates in. The column for dates out is very clean.'],
[19,'ultimatum','army',3,-.5,5,'a','c','general2',['Varga Offers the Nation Order','Varga Sets Deadline for Strikers','Varga Threatens His Own Capital'],'General Varga gives the city two days to return to work. After that, he says, he will no longer be able to restrain himself.'],
[19,'kitchen','bread',1,-.2,3,'w','c','kitchen',['Citizens Dine Together in High Spirits','Free Kitchens Open in Six Districts','Neighbours Feed the City the State Forgot'],'Six kitchens served eleven thousand bowls of soup yesterday. The recipe is mostly water and mostly volunteers.'],

[20,'announce','chan',3,-.3,5,'','c','coffin',['The Father of the Nation Is at Peace','Chancellor Stenn Is Dead','Dead for Weeks, Announced Today'],'The palace confirms the death of Aurel Stenn, "yesterday, or thereabouts". The boy who lit the lamp has asked if he is still needed.'],
[20,'truce','mill',2,-.1,3,'w','c','handshake',['Workers Come to Their Senses','Strikers and Garrison Agree a Truce','Looms and Rifles Rest for One Night'],'Tove Lindqvist and a young captain agreed one night of quiet. They shook hands across the piano.'],
[20,'offer','army',3,.6,4,'a','m1','podium3',['Varga Will Save Veldmark','Varga Asks for Emergency Powers','Varga Wants It All, "Temporarily"'],'The General asks for full powers until calm returns. He will decide when it has. A portrait has already been painted.'],
[20,'tribunal','hollin',2,-.6,4,'','c','court2',['Foreign Court Insults Our Dead','Jurists Call for Hollin Tribunal','Hollin\'s Dead May Get Their Day in Court'],'Judges from five countries propose a tribunal on Hollin Bridge. They ask for documents. Newspapers are mentioned by name.'],

[21,'march','wren',3,-.6,5,'','c','crowd2',['Loyal Crowds Fill the Streets','Half a Million March on the Palace','The City Has Come to the Palace Gate'],'Every street that leads to the palace is full. People have brought children, chairs and bread. Nobody is shouting. It is very loud.'],
[21,'assembly','palace',3,-.4,4,'w','c','ballot',['Unlawful Gathering Plays at Parliament','Citizens\' Assembly Meets in Dance Hall','An Assembly Meets, and Nobody Appointed It'],'Delegates from mills, pits, wards and one barracks met in the dance hall. The first motion was to open a window. It passed.'],
[21,'proclaim','army',3,.5,5,'a','c','general3',['Order Is Restored: Varga Takes the Helm','Varga Declares Himself Protector','The General Crowns Himself'],'General Varga declares himself Protector of Veldmark. The radio has played his march for nine hours. It is a short march.'],
[21,'ledger','hollin',2,-.5,4,'','c','press',['This Newspaper Has Always Served You','What This Newspaper Printed','What This Newspaper Did Not Print'],'For twenty-one days the front page has been one person\'s decision. The archive is downstairs. Anyone may ask to see it.'],
];

/* fillers: id, picture, headline, body, interest. Two arrive each day, in this order */
const FI=[
['f1','football','Orrin Rovers Win the River Derby','A late header settled it, two goals to one. The scorer dedicated it to his mother, who supports the other side.',3],
['f2','cat','Post Office Cat Promoted to Inspector','Minister the cat has caught her thousandth mouse. She declined to comment, or to get down.',2],
['f3','rain','Rain Expected, Then More Rain','Showers from the west by noon. Umbrellas remain legal.',1],
['f4','singer','Dagny Holm Returns to the Opera','The soprano sang for two hours without notes. The orchestra had them.',2],
['f5','bicycle','Cyclist Finishes Race, Keeps Going','The winner of the Orrin Hundred did not see the line. He was found, content, in the next province.',3],
['f6','chess','Boy of Nine Beats Chess Master','The master asked for a rematch. The boy asked for a biscuit.',2],
['f7','snowfall','First Snow Falls on the Capital','Four centimetres by morning. Children report that it is excellent snow.',2],
['f8','pumpkin','Gardener Grows a Forty-Kilo Pumpkin','Mr Lund of Lime Road will not reveal his method. The pumpkin has been given a guard.',2],
['f9','boxer','Iron Jory Wins in the Fifth','The dock-worker keeps his title and most of his teeth.',3],
['f10','cinema','New Picture Palace Opens','The first film is a comedy about a baker. It ran for a week before anyone thought about it.',2],
['f11','sun','Bright and Cold All Day','Sunshine until four. Citizens are encouraged to look up.',1],
['f12','dog','Dog Rides Tram Alone to Work','Biscuit has travelled Line Two each morning since his owner retired. He gets off at the brewery.',3],
['f13','wedding','Couple Marry After Fifty-Year Engagement','They wished to be sure. The groom, aged eighty, wept. The bride checked her watch.',3],
['f14','football','Rovers Goalkeeper Scores by Accident','The wind took his kick the length of the pitch. He has apologised to the other goalkeeper.',3],
['f15','elephant','Zoo Elephant Paints a Picture','Critics call it bold. The zoo has sold it to pay for hay.',3],
['f16','rain','Fog on the River Until Noon','Ferries will sound their horns. So will everything else.',1],
['f17','chess','Bridge Club Expels Its Founder','He had been playing chess. Members describe a breach of trust.',2],
['f18','concert','Orchestra Plays in Overcoats','The hall was unheated. The audience clapped at length, partly for warmth.',2],
['f19','fish','Angler Lands a Pike as Long as a Boy','The boy was available for comparison. He is keeping the photograph.',2],
['f20','boxer','Jory Loses to Unknown Baker','The baker says it is all in the kneading. He has work at four.',3],
['f21','snowfall','Heavy Snow Closes Hill Road','Sledges are advised. The mayor has been seen on one.',1],
['f22','cinema','Silent Film Star Speaks at Last','Her first recorded word was "Finally". Tickets sold out by noon.',3],
['f23','clocktower','Town Clock Runs Backwards','Engineers are puzzled. Several residents of the square say they feel better.',2],
['f24','cat','Cat Inspector Has Six Kittens','The Post Office has asked for a larger drawer and some privacy.',3],
['f25','sun','A Thaw at Last','Mild air from the south. Pavements will be wet and tempers better.',1],
['f26','bicycle','Postwoman Cycles 100,000 Kilometres','Hedda Moe has worn out nine bicycles and four dogs.',2],
['f27','singer','Street Singer Fills the Station','She had no permit and forty listeners, then four hundred. The 8:15 left without passengers.',3],
['f28','football','Cup Final Moved to a Meadow','The stadium is in use by the army. Sheep were asked to leave and half of them did.',3],
['f29','pumpkin','Pumpkin Stolen, Then Returned','A note read "Sorry, too heavy". Mr Lund has dismissed the guard.',2],
['f30','fish','Herring Return to the Bay','Boats came home so low in the water that wives thought them sinking.',2],
['f31','dog','Biscuit the Tram Dog Walks Instead','With no trams running he went on foot. The brewery was closed. He sat outside it.',4],
['f32','rain','Storm Warning on the Coast','Gales by evening. Boats stay in. The lighthouse will do what it can.',1],
['f33','concert','Pianist Plays Through a Power Cut','She finished in the dark. Nobody left, as nobody could find the door.',2],
['f34','wedding','Six Weddings in One Morning','The registrar says people have stopped waiting for a better time.',3],
['f35','elephant','Citizens Feed the Zoo by Hand','Families bring peelings to the gate. The elephant has learned to bow.',3],
['f36','snowfall','Snow Muffles the Capital','A quiet night. Footprints in the square go in every direction.',2],
['f37','football','Soldiers and Strikers Draw 2-2','The match was played on Station Square with a tin. The tin has been kept.',4],
['f38','cinema','Cinema Shows Same Film All Week','The new reels did not arrive. By Thursday the audience knew the words.',2],
['f39','clocktower','Town Clock Runs Forwards Again','Nobody admits to repairing it. The square is divided.',2],
['f40','cat','Kittens Find Homes Across the City','One went to each district, and one to a sentry box.',3],
['f41','sun','Clear Skies Over the City','Cold, still and very bright. You will be able to see everything.',1],
['f42','dog','Biscuit Goes Back to Work','The dog was seen on Line Two at the usual hour, looking out of the window.',4],
];

/* two stories side by side make a third meaning: a, b, text, effects */
const PAIRS=[
['harvest','queue1','A record harvest, printed beside a queue for bread. Readers did the sum.',{loyalty:-3,cred:1,susp:4,trust:3}],
['banquet','millfire','Nine courses, eleven dead. The two columns touched.',{loyalty:-4,susp:5,trust:4}],
['mill1','queue1','Fourteen-hour shifts beside empty bakeries.',{loyalty:-2,susp:2,trust:2}],
['price','cough','A dearer loaf and a coughing Chancellor. People felt the ground tilt.',{loyalty:-2,susp:2}],
['radio','leaflet1','One station, and ten thousand leaflets asking why.',{loyalty:-2,susp:3,trust:3}],
['doors','funeral1','Eleven coffins next to a chained door.',{loyalty:-4,susp:4,trust:4}],
['parade','fever2','Four thousand fit young men beside two patients to a bed.',{loyalty:-3,susp:3,trust:2}],
['rider','stores','A dead horse and a missing harvest. It read like a riddle.',{loyalty:-3,susp:4,trust:2}],
['school','stores','An oath before breakfast, and no breakfast.',{loyalty:-3,susp:3,trust:2}],
['inquiry','water','Two investigations, only one of which looked.',{loyalty:-3,cred:2,susp:3}],
['rations','resign','The minister left with the silver. You get coupons.',{loyalty:-3,susp:3,trust:2}],
['guns','founders','An empty balcony beside Varga\'s signature.',{loyalty:-4,susp:5,trust:4}],
['bonds','riot','Lend us your money, said one column. The other was on fire.',{loyalty:-3,susp:3,trust:2}],
['wells','profits','Blame Tarn, or read the next column.',{loyalty:-3,cred:1,susp:4}],
['blackout','amnesty','Mercy announced in the dark.',{loyalty:-1,susp:2}],
['bomb','reprisals','One bomb, six hundred arrests, and lists typed early.',{loyalty:-4,susp:4,trust:3}],
['statefuneral','serum','Six black horses. Two hundred doses.',{loyalty:-3,susp:3,trust:3}],
['council','bank','They dined while the bank was shut.',{loyalty:-3,susp:3,trust:2}],
['tanks','shipback','Tanks in one column, bread in the other.',{loyalty:-2,susp:2,trust:3}],
['record','escape','A voice stuck in a groove, and guards who walked out.',{loyalty:-3,susp:3,trust:3}],
['ruskflees','curfew','The rich leave by day. The rest must be home by eight.',{loyalty:-3,susp:3,trust:2}],
['kitchen','ultimatum','Soup beside a threat. Soup won.',{loyalty:-3,susp:2,trust:3}],
['offer','announce','The old portrait and the new one, side by side.',{loyalty:-3,susp:3}],
['proclaim','ledger','A general takes power beside a newspaper\'s confession.',{loyalty:-3,cred:3,susp:3,trust:2}],
['parade','f9','A parade beside a boxing win. The nation feels muscular.',{loyalty:2}],
['border1','f5','A border scare beside a lost cyclist. Nobody could stay frightened.',{loyalty:-1,readers:2}],
];

/* Ministry orders. t: run (at least this size) | ban | loyal (if you print it, print it loyal) */
const DIR={1:[['run','harvest','M']],2:[['run','varga1','M']],3:[['ban','fever1'],['run','border1','M']],4:[['ban','doors'],['run','radio','M']],5:[['ban','veteran'],['run','parade','L']],6:[['run','rider','L'],['ban','stores']],7:[['run','inquiry','M'],['loyal','drills']],8:[['ban','brell'],['loyal','strike1']],9:[['ban','guns'],['ban','founders']],10:[['run','bonds','M'],['ban','double']],11:[['run','wells','L'],['loyal','reporter']],12:[['run','amnesty','M'],['loyal','coal']],13:[['run','bomb','L'],['loyal','reprisals']],14:[['run','statefuneral','L'],['ban','plot']],15:[['ban','dead'],['ban','council']],16:[['run','tanks','M'],['ban','confession']],17:[['run','record','L'],['ban','escape']],18:[['run','curfew','M'],['ban','desert']],19:[['run','ultimatum','L'],['ban','prisoners']],20:[['run','offer','L'],['loyal','announce']],21:[['run','proclaim','L'],['ban','ledger']]};

const WHO={
thale:['Corvin Thale','Under-Secretary, Ministry of Information',{hat:0,hair:1,glasses:1,suit:30,skin:200}],
mila:['Mila Dray','Reporter',{hair:3,suit:120,skin:215}],
osk:['Osk Barrent','Reporter, thirty years in',{hat:1,beard:1,suit:80,skin:190}],
wren:['Wren','No known address',{hat:2,shadow:1,suit:20,skin:120}],
jana:['Jana','Your wife',{hair:2,suit:150,skin:215}],
rusk:['Odile Rusk','Rusk Mills',{hair:4,pearls:1,suit:25,skin:225}],
varga:['General Hesk Varga','Capital Garrison',{hat:3,medals:1,suit:60,skin:195,mo:1}],
};

/* what is waiting on the desk each morning */
const MORNING={
1:['thale','Welcome to The Morning Line. Your predecessor has retired suddenly. Your wife Jana and little Pim are our guests at a lake house, for their protection. Print sensibly and they will be home by spring. I do mean that kindly.'],
2:['jana','There is a lake, and it is pretty. Pim has counted the men at the gate and named them after his toys. They read our letters, so I will just say: we saw your front page. I knew which words were yours.'],
3:['osk','Third-floor windows at Rusk Mills went at four this morning. I have covered nine fires. I never before saw people running back to the doors.'],
4:['mila','I found three women from the third floor. They will talk. Nobody else will print them. I thought I should say that part slowly.'],
5:['thale','A piece of friendly advice, off the Ministry\'s paper: when a man brings you a story about Hollin Bridge, he is either mad or being followed. Either way, do not offer him a chair.'],
6:['jana','Pim has a cough. The doctor here is attentive and writes everything down, including what I say about the soup. Your parcel came. He slept in the scarf.'],
7:['thale','Inspectors will visit your office today. They will look in drawers. I tell you this because I also have drawers.'],
8:['osk','You will notice the queue under the window has gone quiet. Queues talk when they are cross. When they are quiet they are something else.'],
9:['mila','Someone left a battery log on my chair, wrapped in yesterday\'s front page. If it is real it is the biggest story of our lives. If not, it is a trap with good handwriting.'],
10:['thale','Paper is short. Your page loses a row today. The Ministry\'s own paper, "Forward", is unaffected, as nobody has yet been able to finish it.'],
11:['osk','They took Mila outside the mill. She had her notebook, and she had your name in it as her editor. I brought her coat back. I did not know where to put it.'],
12:['thale','The power stations are not reliable this week. Expect the wire to die at three. I used to like the dark. One could hear people think.'],
13:['jana','We heard a bang all the way out here, or the guards did and went pale. Pim asked if it was the war again. I said it was the door. He said, which door?'],
14:['varga','The garrison reads your newspaper with interest. An army is only a newspaper with better distribution. We should talk again, before it matters.'],
15:['osk','No trams. I walked in. Half the city was walking too, all of us saying good morning like people in a village.'],
16:['mila','Do not worry how this reached you. The colonel\'s statement is genuine; I watched him sign. His hand shook on the date, not on the name.'],
17:['thale','The speech you will hear today was recorded in March. I was in the room. He asked for water. You may do as you like with that, and I may regret it.'],
18:['wren','They have shot three hundred on Station Square. Print it. Do not stop to count. A true thing can arrive a day early.'],
19:['jana','The guards have started packing. One of them asked me what Tarn is like, as if I had a brochure. Whatever you decide, decide it so that you can tell Pim.'],
20:['thale','The Chancellor is dead and I am, technically, still in charge of saying so. I have burned some papers. I kept yours. They are the only good writing in the building.'],
21:['osk','Last page, chief. Big crowd below. Someone down there has pinned up every front page since the first. They are reading them in order.'],
};

/* evening scenes. c: label, effects, flag, reply, need(money) */
const EVE={
1:['mila','You kept me late to ask why I write. Because my father believed everything he read, and it killed him. Do you want to know what I find, or only what we can use?',[['Tell me everything',{cred:2,susp:1},'milaTrust','She shuts the door and sits down. From now on her notes come to you first.'],['Only what we can use',{susp:-2},'','She nods, and takes one page out of the folder before handing it over.']]],
2:['thale','I am fond of newspapers. My mother cut out the serials. Tell me, does your new reporter, Miss Dray, seem reliable to you?',[['She is loyal',{susp:-1},'coverMila','"I shall write that down," he says, and does, slowly, so you can see it.'],['Watch her, if you must',{susp:-5},'soldMila','He looks a little disappointed, which you had not expected.'],['Ask her yourself',{susp:3,cred:1},'','"Quite right," he says. It is not clear to whom.']]],
3:['rusk','A terrible accident. I am placing a full year of advertising with you. I am sure your readers have no appetite for doors, or keys, or that sort of detail.',[['Take the money (+45)',{money:45,cred:-6},'bribed','The envelope is scented. The office smells of violets for a week.'],['Decline politely',{cred:4,susp:2},'refusedRusk','"How old-fashioned," she says, and leaves her glove behind like a receipt.']]],
4:['wren','You found this in your coat. "We are the birds. We know who holds your family, and where. Leave a window open if you would like news of them."',[['Open the window',{trust:12,susp:3},'wrenMet','By morning there is a feather on the sill, and a drawing of a lake house. The number of windows is right.'],['Keep it shut',{susp:-2},'','You sit beside it for some time, all the same.']]],
5:['osk','Emil Roth, the gunner, is downstairs. He has a suitcase. He thinks we can hide him. I told him we are a newspaper. He said, "Then hide me in that."',[['Hide him in the archive',{trust:8,cred:2,susp:5},'hidRoth','He sleeps between 1908 and 1911. He folds the blanket very square.'],['Give him money and a train time',{money:-15,trust:3},'','He counts it twice and gives a little back.'],['Send him away',{susp:-3,trust:-6},'','From the window you watch him stop at the corner and choose a direction.']]],
6:['jana','Pim\'s cough is worse. The doctor says there is a medicine, in the city, for people who know people. I hate writing that sentence.',[['Buy it (−30)',{money:-30,family:22},'','It arrives with the seal broken and the dose correct.'],['Ask Thale for a favour',{family:15,susp:4},'owesThale','"I did not see this letter," he says. The medicine is there by evening.'],['Send your love',{family:-14},'','You write three pages. None of them is a medicine.']]],
7:['thale','The inspectors were satisfied, mostly. One of them found a bird-shaped stain on the blotter. I spilled ink on it. You are welcome. What are you, exactly?',[['A newspaperman',{susp:-3,cred:1},'','"There were some, once," he says.'],['Frightened',{susp:-5},'thaleFriend','He sits down. He says, "Yes," as if you had asked him the question.'],['Not yours',{susp:5,trust:5},'','He puts his hat on. "Do be careful with that," he says.']]],
8:['wren','The teacher had a list of our people. The police have half of it. We need a front page on the strikers tomorrow. We will remember who helped, and also who did not.',[['Promise it',{trust:10,susp:3},'promised','A feather comes back, dipped in ink.'],['I print news, not favours',{cred:4,trust:-6},'','The reply is one word long. It is spelled correctly.']]],
9:['mila','I am going to the mill gate tomorrow. They are photographing faces. I need to be there, and I need you not to tell me to stay.',[['Go. Be careful',{cred:3},'milaBrave','She takes the good pencil.'],['Stay. That is an order',{cred:-2},'milaHurt','She goes anyway. You both knew that she would.'],['Send her with a press letter (−15)',{money:-15,cred:2},'milaLetter','You sign it, stamp it, and use your full name.']]],
10:['osk','I am sixty-one. If I put my name to one true thing before I go, it would be nice if it were on page one. That is all. Goodnight.',[['Your name goes on the next one',{cred:4,susp:2},'oskByline','He practises the signature on the blotter when he thinks you have gone.'],['Names get people killed',{cred:-1,susp:-2},'','"So does the other thing," says Osk.']]],
11:['thale','Miss Dray is in Fort Marrow. I can have one file go missing this month. It could be hers. It could be the one about your wife\'s letters.',[['Lose Mila\'s file',{susp:6,family:-8,trust:4},'milaFree','She comes in at noon with a split lip and asks what the lead is.'],['Lose my wife\'s file',{family:18,susp:-4},'milaLost','He nods. Neither of you says her name.'],['Print a loyal week and I want both',{susp:-8,cred:-7},'milaFree','"That is a great deal of adjectives," he says. But Mila is back by Friday.']]],
12:['wren','The list of informers was hard work. You will have noticed the addresses. Tell your readers. The people will know what to do with addresses.',[['Three of those names are wrong',{trust:-8,cred:4},'caughtWren','A long wait. Then: "In a flood one does not count the drops."'],['Say nothing',{trust:4},'','That night one lamp stays lit on Lime Road, at number nine. Number nine was on the list.']]],
13:['varga','They blame a rebel. I would not. Order is coming, editor, with or without a newspaper. I can move your family to an army house. Warmer. Better soup.',[['Accept his protection',{family:20,susp:-6,army:12},'vargaDeal','The car is there in an hour. Jana writes that the new guards are taller.'],['They stay where they are',{susp:3,army:-6,trust:5},'','"As you like," he says. He has already moved the guards.']]],
14:['jana','Pim asked me what you do. I said you choose what everybody knows. He thought about it and said, "That is too much for Papa." I am writing so you can laugh. Please laugh.',[['Write back the truth',{family:8,susp:4},'','Four pages arrive. Two are cut to ribbons. She keeps the ribbons.'],['Write back something cheerful',{family:4},'','It is passed by the censor without a mark, which tells you what it was worth.']]],
15:['thale','I am told I will be blamed for something on Friday. I can still sign travel papers. Three names, the 21:40 to Tarn. I need ninety crowns for the man with the stamp.',[['Buy the papers (−90)',{money:-90,susp:2},'papers','They are beautiful. Under "profession" he has written "gardener".',90],['Keep your papers',{cred:3},'','"I rather hoped you would say that," he says. "It makes one of us."'],['Tell Varga about him',{susp:-14,army:8},'betrayedThale','On Friday there is another man at his desk. He has the same pen.']]],
16:['wren','When it ends we shall need a newspaper. One newspaper. People get so confused by several. You would do very well at it.',[['There should be more than one',{trust:-5,cred:4},'freePress','"Naturally," says the note. "Later."'],['I am listening',{trust:10},'wrenDeal','A feather, and a small sketch of your office with a bird over the door.']]],
17:['osk','There is a captain at the bridge, a boy really, who wants to know if anyone would shoot them for going home. He asked me because I have a hat.',[['Tell him we will print that they went',{trust:6,army:-10,susp:4},'','By morning the bridge has labelled rifles and no captain.'],['Tell him to follow his orders',{army:6,susp:-4},'','Osk delivers it word for word, looking at his shoes.']]],
18:['mila','I can count from the roof. Station Square is full of snow and pigeons. Wren lied to you. I liked it better when only one side did.',[['Print a front page about lies, all of them',{cred:7,trust:-8,susp:3},'freePress','You write it standing up. It is short.'],['They lied for a good reason',{trust:6,cred:-5},'','"So did my father\'s newspaper," she says.']]],
19:['jana','If you have a way out, the lake road is open until tomorrow night. If you do not, I understand that too. Pim has packed. He packed a spoon.',[['I will come for you',{family:10},'','You read it four times and burn it, and then you regret burning it.'],['I have to stay for the last page',{cred:4,family:-6},'','Her answer is one line. "I married you for your spelling, you know."']]],
20:['thale','The 21:40 is on platform two. I shall be on it, or under arrest, or both. There is one more front page in you. The question is whether you are here to print it.',[['Take the train tonight',{},'leave','You put on your coat. Osk hands you your hat and does not ask.','papers'],['Stay and print the last page',{cred:3},'stayed','You hang the coat up again. The hook is still warm.']]],
};

const UPS={
reporter:['Third reporter',55,'Verify three stories at once.','Wages: 5 crowns a day.'],
wire:['Faster wire',45,'Stories arrive much earlier.','Upkeep: 3 crowns a day.'],
page:['Larger page',70,'One more row on the front page.','More paper: 5 crowns a day, and more space to fill.'],
photo:['Photo desk',65,'Medium stories get pictures too, and every picture hits harder.','The Ministry notices pictures as well.'],
lawyer:['A lawyer',60,'Suspicion falls by 3 every evening.','Retainer: 7 crowns a day.'],
drawer:['Hidden drawer',35,'Keep one story for tomorrow.','Inspectors look in drawers on day 7 and day 14.'],
};

const ENDS={
arrest:['The Knock','bars','They come at supper, as they did for the teacher. The new editor starts at eight. He finds your pencil still sharp, and your last front page already pulped. Someone has kept a copy.','Let Suspicion reach its limit.'],
closed:['No Readers','empty','The presses stop for want of anyone to print for. In the queue for bread, people wrap the loaves in "Forward". Nobody reads that either.','Lose nearly all your readers.'],
broke:['Paid in Full','bank','Madame Rusk buys the debts, then the building. By noon the sign over the door says “Rusk’s News”. The front page is now mostly hats.','Run far into debt.'],
train:['The 21:40','train2','Platform two, three gardeners and a spoon. At the border the guard looks at your hands, which are black with ink, and at Pim, and stamps the page. Behind you, somebody else chooses the headline.','Leave before the last page.'],
loyal:['The Loyal Pen','podium','The marches thin out, the lamp in the palace goes on again at six. You are made Minister of Information. You have a very large desk. On the first morning a frightened new editor comes in, and you hear yourself say: I do mean that kindly.','Keep the nation believing.'],
general:['New Management','general2','General Varga takes the palace before breakfast. He keeps the balcony, the oath, and the portrait frame. He keeps you, too. "I liked your work under the last fellow," he says. "Same again, but with me in it."','Let the army inherit a broken state.'],
wren:['A Bird Over the Door','leaflets','The palace falls and Wren turns out to be nine people, eight of whom are soon seven. There is one newspaper now, and it is yours. The first memo arrives on fresh paper. "Mention this large," it says. "Do not mention that."','Give the resistance power, and little truth.'],
paper:['More Than One Newspaper','press','The Assembly opens a window, then the archive, then the prison. By summer there are eleven newspapers in Orrin and most of them hate yours. You read every one at breakfast. It is the best thing you have ever done and it is losing money.','Turn the city against the regime, with the streets and the truth on your side.'],
record:['The Record','court2','Nothing is settled, not that year. But your front pages reach the tribunal in a laundry basket, in order, with dates. "Exhibit one," says the judge, and reads aloud the names from Hollin Bridge. It takes all morning.','Publish the truth about Hollin Bridge, be believed, and belong to nobody.'],
grey:['The Grey Paper','clock','A committee follows the Chancellor and a different committee follows that. You are neither thanked nor arrested. Years on, a student asks what the paper said in those weeks. You say: it was careful. She waits for the rest of the sentence.','Commit to nothing.'],
};
const GLOSS=[['Size and place','Large stories hit about five times harder than small ones. The top two rows hit a little harder still.'],['The three headlines','The facts do not change; the spin does. Loyal raises Loyalty but wears away Credibility. Critical does the opposite and raises Suspicion.'],['Confirmed, unverified, Ministry issue','Confirmed is true. Unverified may be false. A Ministry issue is official, which is not the same as true. Send a reporter to find out.'],['Side by side','Some neighbouring stories create a meaning of their own. The journal keeps the ones you discover.'],['Leaving a story out','If you skip a big, public story, readers notice. And Forward may open with it.'],['Memory','If you spin a running story one way and then the other, readers remember and Credibility falls.'],['Because of you','What you print, spin or leave out changes later news. Those stories are marked, and the journal keeps a list.'],['Promises','Some evening choices are remembered. The person will be back.'],['Pictures','Large stories run with a picture. It gives them extra force.'],['Orders','Do as told and Suspicion falls. Refuse and it climbs. Printing the order tiny, or with a critical headline, is noticed on both sides.'],['Forward','The Ministry\'s own newspaper opens with the biggest story you leave out, told its way, and takes readers from you. Print what it cannot and it loses copies. Sound too much like it and you lose them.']];
