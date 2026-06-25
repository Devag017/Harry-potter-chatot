from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# ─────────────────────────────────────────────
#  HARRY POTTER KNOWLEDGE BASE
# ─────────────────────────────────────────────
KB = [
    # ── Characters ──
    ("harry potter", "Harry James Potter is the main protagonist of the series. Born on 31 July 1980 to James and Lily Potter, he survived Voldemort's Killing Curse as a baby, which left a lightning-bolt scar on his forehead. He attended Hogwarts, was sorted into Gryffindor, and became one of the greatest wizards of his age. He destroyed Voldemort's Horcruxes and defeated him in the Battle of Hogwarts. He later married Ginny Weasley and had three children: James Sirius, Albus Severus, and Lily Luna."),
    ("hermione granger", "Hermione Jean Granger is Harry's best friend and the brightest witch of her age. Born to Muggle dentist parents, she was a Gryffindor at Hogwarts and was known for her vast magical knowledge and dedication to study. She played a crucial role in defeating Voldemort. After the war, she married Ron Weasley, had two children (Rose and Hugo), and rose to become Minister for Magic."),
    ("ron weasley", "Ronald Bilius Weasley is Harry's other best friend, the sixth child of the Weasley family. A pure-blood wizard from a loving but poor family, Ron was fiercely loyal and brave. He was a Gryffindor and later an Auror. He married Hermione Granger and had two children: Rose and Hugo Weasley."),
    ("dumbledore", "Albus Percival Wulfric Brian Dumbledore was Headmaster of Hogwarts and widely considered the greatest wizard of his time. He founded the Order of the Phoenix and guided Harry to defeat Voldemort. He wielded the Elder Wand. He was killed by Severus Snape on top of the Astronomy Tower on Dumbledore's own orders, as he was already dying from a Horcrux curse."),
    ("voldemort", "Lord Voldemort, born Tom Marvolo Riddle on 31 December 1926, was the most powerful Dark wizard of all time. He split his soul into seven Horcruxes to achieve immortality. He was defeated by Harry Potter twice — first as a baby in Godric's Hollow in 1981, and finally in the Battle of Hogwarts in 1998, after all his Horcruxes were destroyed."),
    ("snape", "Severus Snape was a double agent who appeared to serve Voldemort but was secretly loyal to Dumbledore — and ultimately to his love for Lily Potter. He was a Half-Blood Prince, a skilled Potions Master, and a Legilimens. He was killed by Voldemort's snake Nagini. Harry named his son Albus Severus in his honour."),
    ("draco malfoy", "Draco Malfoy was Harry's rival at Hogwarts, sorted into Slytherin. Born into a pure-blood Death Eater family, he was tasked by Voldemort to kill Dumbledore. Though he could not do it, he struggled between his family's dark expectations and his own conscience. He eventually redeemed himself and had a son, Scorpius Malfoy."),
    ("neville longbottom", "Neville Longbottom was born the same day as Harry and was also a candidate for 'The Chosen One'. Sorted into Gryffindor, he grew from a timid, forgetful boy into a courageous hero. In the Battle of Hogwarts, he pulled the sword of Gryffindor from the Sorting Hat and destroyed Nagini, Voldemort's last Horcrux. He later became Professor of Herbology at Hogwarts."),
    ("luna lovegood", "Luna Lovegood was a Ravenclaw student known for her dreamy, eccentric personality and her belief in magical creatures others dismissed as myths. She was a loyal member of Dumbledore's Army. Her father edited The Quibbler. She later became a famous Magizoologist and married Rolf Scamander."),
    ("ginny weasley", "Ginevra Molly Weasley is Ron's younger sister. She was possessed by Tom Riddle's diary Horcrux in her first year. She grew up to be a talented witch and skilled Quidditch player. She married Harry Potter and had three children with him."),
    ("sirius black", "Sirius Black was Harry's godfather and James Potter's best friend. Wrongly imprisoned in Azkaban for 12 years for allegedly betraying the Potters (the real traitor was Peter Pettigrew), he escaped and helped Harry. He was killed by his cousin Bellatrix Lestrange during the Battle of the Department of Mysteries."),
    ("remus lupin", "Remus John Lupin was a Marauder (Moony), a werewolf, and one of the finest Defence Against the Dark Arts teachers Hogwarts ever had. He was a member of the Order of the Phoenix. He married Nymphadora Tonks and had a son, Teddy. Both Lupin and Tonks were killed in the Battle of Hogwarts."),
    ("bellatrix", "Bellatrix Lestrange (née Black) was Voldemort's most devoted and dangerous Death Eater. She tortured Neville's parents, the Longbottoms, into insanity. She killed Sirius Black and many others. She was finally killed by Molly Weasley during the Battle of Hogwarts."),
    ("fred george weasley", "Fred and George Weasley were the twin sons of the Weasley family, famous for their pranks, humour, and creativity. They founded Weasleys' Wizard Wheezes joke shop in Diagon Alley. Tragically, Fred was killed in the Battle of Hogwarts during an explosion."),
    ("hagrid", "Rubeus Hagrid is the half-giant Keeper of Keys and Grounds at Hogwarts and later Care of Magical Creatures teacher. He was the one who delivered baby Harry to the Dursleys and later introduced Harry to the wizarding world. He was expelled from Hogwarts in his third year after being falsely blamed for opening the Chamber of Secrets."),
    ("peter pettigrew", "Peter Pettigrew, also called Wormtail, was a Marauder who betrayed James and Lily Potter to Voldemort. He faked his own death and hid as Ron's rat Scabbers for 12 years. He cut off his own hand to resurrect Voldemort. He was eventually killed by the silver hand Voldemort gave him when it turned on him."),
    ("cedric diggory", "Cedric Diggory was a Hufflepuff student and the Hogwarts champion in the Triwizard Tournament. He was killed by Peter Pettigrew on Voldemort's orders in the graveyard at Little Hangleton — the first death Harry witnessed directly."),
    ("dobby", "Dobby was a house-elf who served the Malfoy family until Harry tricked Lucius Malfoy into freeing him. He became a loyal friend to Harry and saved his life multiple times. He was killed by Bellatrix Lestrange's knife in Malfoy Manor while helping Harry and his friends escape. Harry buried him at Shell Cottage."),

    # ── Hogwarts & Houses ──
    ("hogwarts", "Hogwarts School of Witchcraft and Wizardry is a magical boarding school in Scotland, founded over a thousand years ago by Godric Gryffindor, Helga Hufflepuff, Rowena Ravenclaw, and Salazar Slytherin. It has seven years of education. The castle features moving staircases, talking portraits, ghosts, and the Great Hall with its enchanted ceiling."),
    ("gryffindor", "Gryffindor is one of the four Hogwarts houses, founded by Godric Gryffindor. It values bravery, nerve, chivalry, and daring. Its colours are scarlet and gold, its symbol is the lion, and its ghost is Nearly Headless Nick. Notable members include Harry Potter, Hermione Granger, Ron Weasley, Albus Dumbledore, and the Weasley family."),
    ("slytherin", "Slytherin is one of the four Hogwarts houses, founded by Salazar Slytherin. It values ambition, cunning, leadership, and resourcefulness. Its colours are green and silver, its symbol is the serpent, and its ghost is the Bloody Baron. Notable members include Voldemort (Tom Riddle), Draco Malfoy, Severus Snape, and Merlin."),
    ("ravenclaw", "Ravenclaw is one of the four Hogwarts houses, founded by Rowena Ravenclaw. It values intelligence, wisdom, creativity, and wit. Its colours are blue and bronze, its symbol is the eagle, and its ghost is the Grey Lady (Helena Ravenclaw). Notable members include Luna Lovegood, Cho Chang, and Filius Flitwick."),
    ("hufflepuff", "Hufflepuff is one of the four Hogwarts houses, founded by Helga Hufflepuff. It values hard work, patience, loyalty, and fair play. Its colours are yellow and black, its symbol is the badger, and its ghost is the Fat Friar. Notable members include Cedric Diggory, Nymphadora Tonks, and Newt Scamander."),
    ("sorting hat", "The Sorting Hat is a sentient hat that belonged to Godric Gryffindor. It sorts first-year students into the four Hogwarts houses by examining their minds and personalities. It sings a song at the start of each year. It can also pull the sword of Gryffindor from within itself for a true Gryffindor in need."),

    # ── Spells ──
    ("expelliarmus", "Expelliarmus is the Disarming Charm. It forces the target to drop whatever they are holding, usually their wand. It is Harry Potter's signature spell, which he used to defeat Voldemort in their final duel. The spell produces a flash of scarlet light."),
    ("avada kedavra", "Avada Kedavra is one of the three Unforgivable Curses — the Killing Curse. It causes instant death and produces a flash of green light. There is no counter-curse; the only known person to survive it was Harry Potter, protected by his mother Lily's self-sacrificial love."),
    ("crucio", "Crucio (the Cruciatus Curse) is one of the three Unforgivable Curses. It inflicts unbearable pain on the victim. Prolonged exposure drove Frank and Alice Longbottom (Neville's parents) to madness. Using it with genuine desire to cause pain is required for it to work effectively."),
    ("imperio", "Imperio (the Imperius Curse) is one of the three Unforgivable Curses. It places the victim under the complete control of the caster, forcing them to do whatever the caster wishes. During Voldemort's first reign, many Death Eaters claimed they acted under the Imperius Curse."),
    ("lumos", "Lumos is a charm that creates a beam of light from the tip of the caster's wand, similar to a torch. Its counter-charm is Nox, which extinguishes the light."),
    ("wingardium leviosa", "Wingardium Leviosa is the Levitation Charm, one of the first spells taught at Hogwarts. It levitates objects. Hermione famously corrected Ron's pronunciation in their first year: 'It's Levi-O-sa, not Levio-SA.'"),
    ("patronus", "The Patronus Charm (Expecto Patronum) conjures a Patronus — a magical guardian that repels Dementors and Lethifolds. A full Patronus takes the form of an animal that represents the caster. Harry's Patronus is a stag (like his father's Animagus form). Hermione's is an otter, Ron's is a Jack Russell terrier, and Snape's is a doe — symbolising his eternal love for Lily Potter."),
    ("alohomora", "Alohomora is the Unlocking Charm, used to open locked doors and windows. Harry, Ron, and Hermione used it to get past the locked door in their first year at Hogwarts."),
    ("accio", "Accio is the Summoning Charm. It brings an object to the caster from a distance. Harry used it to summon his Firebolt during the first task of the Triwizard Tournament."),
    ("sectumsempra", "Sectumsempra is a dark spell invented by Severus Snape (the Half-Blood Prince). It slashes the target as if with an invisible sword, causing severe lacerations. Harry used it on Draco Malfoy not knowing what it did."),
    ("riddikulus", "Riddikulus is the charm used against a Boggart — a shape-shifting creature that takes the form of the caster's greatest fear. The charm forces the Boggart into a humorous form, weakening it through laughter."),
    ("obliviate", "Obliviate is the Memory Charm, used to erase or alter a person's memories. Hermione used it on her own parents to protect them by making them forget they had a daughter."),

    # ── Magical Objects ──
    ("horcrux", "A Horcrux is an object in which a dark wizard hides a fragment of their soul to achieve immortality. Creating one requires committing murder to split the soul. Voldemort created seven Horcruxes: Tom Riddle's diary, Marvolo Gaunt's ring, Slytherin's locket, Hufflepuff's cup, Ravenclaw's diadem, Nagini the snake, and Harry Potter (accidentally). All were destroyed before Voldemort could be killed."),
    ("deathly hallows", "The Deathly Hallows are three legendary magical objects: the Elder Wand (the most powerful wand ever made), the Resurrection Stone (which can summon the shades of the dead), and the Cloak of Invisibility (a perfect, permanent invisibility cloak). Together they make the owner the Master of Death. Harry united all three, then chose to keep only the Cloak."),
    ("elder wand", "The Elder Wand is the most powerful wand in existence, also called the Deathstick. It was created by Death (according to legend) or by Antioch Peverell. Its allegiance passes when its owner is defeated. Dumbledore held it, then Draco Malfoy disarmed Dumbledore, then Harry disarmed Draco — making Harry its true master. Harry snapped it after defeating Voldemort."),
    ("resurrection stone", "The Resurrection Stone is one of the Deathly Hallows. It can bring back shadows of the dead, though they are incomplete, like echoes. It was set into Marvolo Gaunt's ring, which Dumbledore destroyed as a Horcrux. Harry used it in the Forbidden Forest to summon the shades of his parents, Sirius, and Lupin before facing Voldemort."),
    ("invisibility cloak", "Harry's Invisibility Cloak is one of the Deathly Hallows, passed down through the Peverell line to James Potter and then to Harry. Unlike ordinary invisibility cloaks, it never fades or fails. It provides complete, permanent concealment."),
    ("marauders map", "The Marauder's Map is a magical document that shows every inch of Hogwarts castle and grounds, including all secret passages, and the real-time location of every person inside. It was created by the Marauders: Moony (Lupin), Wormtail (Pettigrew), Padfoot (Sirius), and Prongs (James Potter). To open it: 'I solemnly swear that I am up to no good.' To clear it: 'Mischief managed.'"),
    ("philosopher stone", "The Philosopher's Stone (Sorcerer's Stone in the US) is a legendary alchemical substance capable of turning any metal into gold and producing the Elixir of Life, which grants immortality. It was created by Nicolas Flamel. Voldemort tried to steal it in Harry's first year. Dumbledore had it destroyed."),
    ("triwizard cup", "The Triwizard Cup was the prize for winning the Triwizard Tournament. In Harry's fourth year, Barty Crouch Jr. (disguised as Mad-Eye Moody) turned it into a Portkey that transported Harry and Cedric to the graveyard where Voldemort was resurrected."),
    ("time turner", "A Time-Turner is a magical hourglass device that allows the user to travel back in time. Hermione used one in her third year to attend extra classes. Harry and Hermione used it to save Sirius Black and Buckbeak. The Ministry's Time-Turners were all destroyed in the Battle of the Department of Mysteries."),

    # ── Magical Creatures ──
    ("dementor", "Dementors are dark creatures that feed on happiness, hope, and positive emotions, leaving their victims in despair. They guard Azkaban. Their worst attack is the Dementor's Kiss — sucking out a person's soul. The only defence is the Patronus Charm. They were ultimately driven away by Voldemort's defeat."),
    ("hippogriff", "A Hippogriff is a magical creature with the front half of an eagle and the back half of a horse. They are proud creatures and must be approached with a bow. Buckbeak was a Hippogriff that Hagrid kept in Care of Magical Creatures class. Draco insulted him and was scratched, leading to a wrongful execution order, but Harry and Hermione rescued Buckbeak using the Time-Turner."),
    ("basilisk", "A Basilisk is a giant serpent, the King of Serpents. Looking directly into its eyes causes instant death; a reflection or indirect view causes Petrification. It lives for hundreds of years. Salazar Slytherin's Basilisk lived in the Chamber of Secrets for 1000 years until Harry killed it with the sword of Gryffindor in his second year."),
    ("phoenix", "A Phoenix is a magical bird with crimson and gold plumage. Phoenixes burst into flame when they die and are reborn from their own ashes. Their tears have powerful healing properties and their feathers make powerful wand cores. Dumbledore's phoenix, Fawkes, was loyal to him and helped Harry in the Chamber of Secrets by blinding the Basilisk and carrying Harry, Ron, Ginny, and Lockhart out."),
    ("dragon", "Dragons are large, fire-breathing magical reptiles. There are many species including Hungarian Horntail, Norwegian Ridgeback, and Chinese Fireball. Harry faced a Hungarian Horntail in the first task of the Triwizard Tournament. Hagrid hatched a Norwegian Ridgeback called Norbert (later Norberta) illegally."),
    ("house elf", "House-elves are magical creatures bound to serve a family or institution. They are freed by receiving an item of clothing from their master. Dobby was the Malfoys' house-elf until Harry freed him. Kreacher served the Black family. Hermione founded S.P.E.W. (Society for the Promotion of Elfish Welfare) to advocate for their rights."),
    ("werewolf", "Werewolves are humans who transform into dangerous wolf-like creatures on the night of the full moon. The transformation is uncontrollable and painful unless Wolfsbane Potion is taken. Remus Lupin was a werewolf, bitten as a child by Fenrir Greyback. Greyback was a savage werewolf who deliberately targeted children."),
    ("nagini", "Nagini was Voldemort's giant snake and one of his Horcruxes — the last one destroyed. She was with Voldemort from the time he was in Albania. She killed Severus Snape on Voldemort's orders. She was killed by Neville Longbottom with the Sword of Gryffindor during the Battle of Hogwarts."),

    # ── Locations ──
    ("diagon alley", "Diagon Alley is a hidden magical shopping street in London, accessible through the Leaky Cauldron. It contains Gringotts Bank (run by goblins), Ollivanders wand shop, Flourish and Blotts bookshop, Madam Malkin's robes, Quality Quidditch Supplies, and Weasleys' Wizard Wheezes. It is where Hogwarts students buy their school supplies."),
    ("azkaban", "Azkaban is the wizarding prison located on a remote island in the North Sea. It was guarded by Dementors who drain happiness from prisoners. Sirius Black was its most famous escapee. After the Second Wizarding War, Dementors were removed and replaced by Aurors as guards."),
    ("hogsmeade", "Hogsmeade is the only all-wizarding village in Britain, located near Hogwarts. Third-year and above Hogwarts students can visit on weekends. Notable locations include The Three Broomsticks pub, Honeydukes sweet shop, Zonko's joke shop, and the Shrieking Shack."),
    ("platform 9 3/4", "Platform Nine and Three-Quarters is a hidden magical platform at King's Cross Station, London. It is accessed by walking through the barrier between platforms 9 and 10. The Hogwarts Express departs from here every 1 September at 11:00 AM."),
    ("chamber of secrets", "The Chamber of Secrets is a hidden chamber deep beneath Hogwarts, created by Salazar Slytherin. It can only be opened by a Parselmouth (someone who speaks Parseltongue). It housed a Basilisk that only the Heir of Slytherin could control. Tom Riddle's diary Horcrux opened it using Ginny Weasley in Harry's second year."),
    ("department of mysteries", "The Department of Mysteries is a secretive division of the Ministry of Magic where Unspeakables research mysterious aspects of magic such as time, space, thought, and love. It contains the Hall of Prophecy (where Voldemort's and Harry's prophecy was stored) and the Veil of Death. Sirius Black was killed here."),
    ("grimmauld place", "Number Twelve, Grimmauld Place is the ancestral home of the Black family in London. It served as headquarters for the Order of the Phoenix. The house-elf Kreacher lived there. It contains many dark artefacts and a portrait of the screaming Mrs. Black on the wall."),

    # ── Quidditch ──
    ("quidditch", "Quidditch is the most popular sport in the wizarding world, played on broomsticks. Two teams of seven players: three Chasers (score goals with the Quaffle), two Beaters (hit Bludgers at opponents), one Keeper (guards the goal posts), and one Seeker (catches the Golden Snitch, ending the game and earning 150 points). Harry was a natural Seeker from his first year."),
    ("golden snitch", "The Golden Snitch is the smallest ball in Quidditch — a tiny, winged, walnut-sized golden ball that moves at incredible speed. The Seeker must catch it to end the game. Catching it earns 150 points. Harry swallowed his first Snitch accidentally as a first-year, which is why it had the inscription 'I open at the close' — it opened at the moment of Harry's death."),
    ("firebolt", "The Firebolt was the fastest broomstick in the world when Harry received it anonymously in his third year. It was later revealed to be sent by Sirius Black. Harry used it as Seeker for Gryffindor and in the first task of the Triwizard Tournament."),

    # ── Books ──
    ("philosopher's stone book", "Harry Potter and the Philosopher's Stone (1997) is the first book. Harry discovers he is a wizard on his 11th birthday, enters Hogwarts, and foils Quirrell/Voldemort's attempt to steal the Philosopher's Stone."),
    ("chamber of secrets book", "Harry Potter and the Chamber of Secrets (1998) is the second book. A monster is Petrifying students. Harry discovers he is a Parselmouth and ultimately defeats the Basilisk in the Chamber of Secrets, destroying Tom Riddle's diary."),
    ("prisoner of azkaban book", "Harry Potter and the Prisoner of Azkaban (1999) is the third book. Sirius Black escapes Azkaban. Harry learns about the Marauders, discovers Scabbers is Peter Pettigrew, and uses a Time-Turner to save Sirius and Buckbeak."),
    ("goblet of fire book", "Harry Potter and the Goblet of Fire (2000) is the fourth book. Harry is mysteriously entered in the Triwizard Tournament, Cedric Diggory is murdered, and Voldemort is resurrected using Harry's blood in a dark ritual."),
    ("order of the phoenix book", "Harry Potter and the Order of the Phoenix (2003) is the fifth book. Voldemort's return is denied by the Ministry. Harry leads Dumbledore's Army. Sirius Black is killed at the Department of Mysteries. The prophecy about Harry and Voldemort is revealed."),
    ("half blood prince book", "Harry Potter and the Half-Blood Prince (2005) is the sixth book. Harry learns about Voldemort's Horcruxes from Dumbledore's memories. Snape kills Dumbledore on the Astronomy Tower. Harry vows to find and destroy the remaining Horcruxes."),
    ("deathly hallows book", "Harry Potter and the Deathly Hallows (2007) is the seventh and final book. Harry, Ron, and Hermione hunt down Horcruxes. Harry sacrifices himself and survives due to Voldemort's use of Harry's blood. In the Battle of Hogwarts, all Horcruxes are destroyed and Voldemort is finally killed."),

    # ── Other ──
    ("marauders", "The Marauders were four friends at Hogwarts: James Potter (Prongs), Sirius Black (Padfoot), Remus Lupin (Moony), and Peter Pettigrew (Wormtail). They created the Marauder's Map and became unregistered Animagi (except Lupin, who was a werewolf). James, Sirius, and Peter became Animagi to keep Lupin company during full moons."),
    ("order of the phoenix", "The Order of the Phoenix is a secret society founded by Dumbledore to fight Voldemort and the Death Eaters. Members include Harry's parents, Sirius Black, Remus Lupin, Mad-Eye Moody, Molly and Arthur Weasley, and others. It was reformed for the Second Wizarding War."),
    ("death eaters", "Death Eaters are Voldemort's followers, marked with the Dark Mark (a skull with a snake tongue) on their left forearm. They can use the Mark to summon Voldemort or be summoned. Notable Death Eaters include Bellatrix Lestrange, Lucius Malfoy, Peter Pettigrew, and Severus Snape (though Snape was a spy)."),
    ("prophecy", "The prophecy made by Sybill Trelawney states: 'The one with the power to vanquish the Dark Lord approaches... born to those who have thrice defied him, born as the seventh month dies... and the Dark Lord will mark him as his equal, but he will have power the Dark Lord knows not.' Voldemort chose Harry over Neville Longbottom, thus fulfilling the prophecy himself."),
    ("parseltongue", "Parseltongue is the language of serpents. It is a rare ability usually associated with dark wizards and descendants of Salazar Slytherin. Voldemort could speak it. Harry gained the ability when Voldemort's Killing Curse gave him a piece of Voldemort's soul; he lost the ability after the Horcrux within him was destroyed."),
    ("animagus", "An Animagus is a witch or wizard who can transform into an animal at will. This requires years of difficult, unregistered practice. James Potter was a stag, Sirius Black was a black dog, Peter Pettigrew was a rat, and Rita Skeeter was a beetle. McGonagall was a registered Animagus — a tabby cat."),
    ("legilimency", "Legilimency is the magical skill of reading another person's mind. Occlumency is the skill of blocking Legilimency. Voldemort was a master Legilimens. Dumbledore and Snape also excelled at it. Snape was tasked with teaching Harry Occlumency to shield his mind from Voldemort."),
    ("gringotts", "Gringotts is the only wizarding bank in Britain, located in Diagon Alley and run by goblins. Vaults are deep underground and accessible by cart. Voldemort hid one of his Horcruxes (Hufflepuff's cup) in the Lestrange vault. Harry, Ron, and Hermione broke into Gringotts in Deathly Hallows, escaping on a dragon."),
    ("triwizard tournament", "The Triwizard Tournament is a magical competition between three wizarding schools: Hogwarts, Beauxbatons, and Durmstrang. One champion per school is selected by the Goblet of Fire. The three tasks in Harry's fourth year were: face a dragon, rescue hostages from the Black Lake, and navigate a dangerous magical maze. It was revived after a long break due to its high casualty rate."),
    ("dumbledores army", "Dumbledore's Army (DA) was a secret student Defence Against the Dark Arts group formed in Harry's fifth year, when Umbridge refused to teach practical magic. Harry led the group, which met in the Room of Requirement. Members included Neville, Luna, Ginny, Fred, George, and many others. They played a key role in the Battle of Hogwarts."),
    ("room of requirement", "The Room of Requirement (also called the Come and Go Room) is a magical room on the seventh floor of Hogwarts that appears only when someone truly needs it and transforms into whatever space is required. Harry used it for DA meetings. It also contains the Room of Hidden Things where Draco hid the Vanishing Cabinet and where the diadem Horcrux was kept."),
    ("floo powder", "Floo Powder is a glittery powder used to travel through the Floo Network — a system of connected fireplaces. A witch or wizard throws Floo Powder into a fire, steps in, and calls out their destination clearly. The fire turns green. Harry mispronounced 'Diagon Alley' and ended up in Knockturn Alley."),
    ("nimbus 2000", "The Nimbus 2000 was a top-of-the-line racing broomstick given to Harry by Professor McGonagall when he joined the Gryffindor Quidditch team as a first-year. It was later destroyed by the Whomping Willow in Harry's third year. It was succeeded by the Nimbus 2001 (given to Slytherin by Lucius Malfoy) and then the Firebolt."),
    ("nearly headless nick", "Nearly Headless Nick (Sir Nicholas de Mimsy-Porpington) is the ghost of Gryffindor house. His head is nearly (but not completely) severed, which is why he cannot join the Headless Hunt. He was executed on 31 October 1492 but the axe wasn't sharp enough to fully remove his head."),
    ("peeves", "Peeves is a poltergeist at Hogwarts — not a ghost, but a spirit of chaos. He causes mischief throughout the school, dropping things, throwing water balloons, and spreading mayhem. He is immune to most teacher authority but would obey the Bloody Baron. He actually helped defend Hogwarts during the Battle of Hogwarts."),
    ("whomping willow", "The Whomping Willow is a violent magical tree on the Hogwarts grounds that attacks anyone who comes near it. It was planted to hide the secret entrance to the Shrieking Shack — a tunnel Lupin used to transform away from the school during full moons. The Weasley's car crashed into it in Harry's second year."),
    ("j.k. rowling", "J.K. Rowling (Joanne Kathleen Rowling) is the British author who wrote the Harry Potter series. She conceived the idea on a delayed train from Manchester to London in 1990. The first book was published in 1997. The series has sold over 500 million copies worldwide and is the best-selling book series in history."),
    ("chosen one", "The Chosen One is a title given to Harry Potter based on the prophecy: that a boy born at the end of July to parents who defied Voldemort three times would have the power to defeat the Dark Lord. Voldemort's own actions in choosing Harry and giving him powers fulfilled the prophecy."),
]

# ─────────────────────────────────────────────
#  Search the KB
# ─────────────────────────────────────────────
def find_answer(question):
    q = question.lower().strip()
    q = re.sub(r"[?!.,']", "", q)

    # Score each entry
    best_score = 0
    best_answer = None

    for keywords, answer in KB:
        kw_list = [k.strip() for k in keywords.split(",")]
        score = 0
        for kw in kw_list:
            if kw in q:
                score += len(kw.split())   # longer match = higher score
        if score > best_score:
            best_score = score
            best_answer = answer

    # Also check if any word from the question appears in answers
    if best_score == 0:
        words = [w for w in q.split() if len(w) > 3]
        for keywords, answer in KB:
            for w in words:
                if w in keywords:
                    best_answer = answer
                    best_score = 1
                    break

    return best_answer if best_score > 0 else None


FALLBACK = (
    "Hmm, my knowledge of that specific topic is a bit hazy... "
    "Try asking about characters (Harry, Hermione, Voldemort, Snape, Dumbledore), "
    "spells (Expelliarmus, Patronus, Avada Kedavra), magical objects (Horcruxes, Deathly Hallows), "
    "houses (Gryffindor, Slytherin), creatures (Basilisk, Dementor), "
    "or places (Hogwarts, Diagon Alley, Azkaban)!"
)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "").strip()

    if not user_msg:
        return jsonify({"reply": "Please ask me something about the wizarding world!"})

    answer = find_answer(user_msg)
    reply = answer if answer else FALLBACK
    return jsonify({"reply": reply})


if __name__ == "__main__":
    print("🧙 Starting Harry Potter Chatbot...")
    print("🌐 Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000)
