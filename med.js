/* Gram Slam: every medical fact the game uses lives in this file. */
(function (root) {
'use strict';
/* three vials. Each holds one drug at a time; refills belong to the vial, never to a drug */
const VIALS = [
  { id: 'narrow', vial: 'Narrow', tip: 'Cheap', start: 110, cap: 240, free: 40, pack: 30, cost: 5, opts: [
    { id: 'pen', name: 'Penicillin G', short: 'Penicillin', color: 0xffd23f },
    { id: 'cefaz', name: 'Cefazolin', short: 'Cefazolin', color: 0xff9a3d },
    { id: 'ampsul', name: 'Ampicillin-sulbactam', short: 'Amp-sulbactam', color: 0xffee9c }] },
  { id: 'step', vial: 'Step-up', tip: 'Moderate', start: 60, cap: 180, free: 25, pack: 30, cost: 25, opts: [
    { id: 'azi', name: 'Azithromycin', short: 'Azithromycin', color: 0x35d67c, slow: 2.2 },
    { id: 'doxy', name: 'Doxycycline', short: 'Doxycycline', color: 0xa6e34a, slow: 0 },
    { id: 'clin', name: 'Clindamycin', short: 'Clindamycin', color: 0x22c5b4, slow: 0 }] },
  { id: 'reserve', vial: 'Reserve', tip: 'Very expensive', start: 24, cap: 80, free: 10, pack: 30, cost: 140, opts: [
    { id: 'ceftri', name: 'Ceftriaxone', short: 'Ceftriaxone', color: 0x3f8cff },
    { id: 'vanc', name: 'Vancomycin', short: 'Vancomycin', color: 0x7b6bff },
    { id: 'mero', name: 'Meropenem', short: 'Meropenem', color: 0xff6fa8 }] },
  /* not chosen on the case card. The four mini bosses each leave one letter, and it works only as a set */
  { id: 'ripe', vial: 'RIPE', tip: 'TB only', start: 0, cap: 200, free: 60, pack: 40, cost: 50, opts: [
    { id: 'ripe', name: 'RIPE', short: 'RIPE', color: 0xff6a3d }] }
];
/* what each letter is, and the side effect boards ask about */
const RIPE = {
  R: { n: 'Rifampin', w: 'Turns urine and tears orange, and speeds up liver enzymes' },
  I: { n: 'Isoniazid', w: 'Can cause neuropathy. Give vitamin B6 with it' },
  P: { n: 'Pyrazinamide', w: 'Raises uric acid, so it can set off gout' },
  E: { n: 'Ethambutol', w: 'Can cause optic neuritis. Red and green fade first' }
};
const DRUG = {}; VIALS.forEach((v, i) => v.opts.forEach((o, k) => DRUG[o.id] = { ...o, v: i, k }));

/* how well each drug works in the game, 0 to 1. Anything missing does nothing */
const RX = {
  viridans: { pen: 1, cefaz: .8, ampsul: .9, azi: .4, doxy: .2, clin: .6, ceftri: 1, vanc: .75, mero: 1 },
  anaer: { pen: .3, ampsul: 1, clin: .75, ceftri: .2, mero: 1 },
  gas: { pen: 1, cefaz: .8, ampsul: .9, azi: .5, doxy: .2, clin: .8, ceftri: 1, vanc: .75, mero: 1 },
  hflu: { cefaz: .15, ampsul: .7, azi: .5, doxy: .5, ceftri: 1, mero: 1 },
  pertussis: { azi: 1 },
  mssa: { cefaz: 1, ampsul: .8, azi: .25, doxy: .5, clin: .7, ceftri: .6, vanc: .5, mero: .9 },
  myco: { azi: 1, doxy: 1 },
  legio: { azi: 1, doxy: .75 },
  pneumo: { pen: 1, cefaz: .5, ampsul: .9, azi: .35, doxy: .5, clin: .5, ceftri: 1, vanc: .75, mero: 1 },
  kleb: { cefaz: .4, ampsul: .35, doxy: .25, ceftri: 1, mero: 1 },
  esbl: { doxy: .15, mero: 1 },
  staph: { doxy: .5, clin: .45, vanc: 1 },
  pseudo: { mero: 1 }, mtb: { ripe: 1 },
  adeno: {}, para: {}, rsv: {}
};
RX.mrsaB = RX.staph; RX.pseudoB = RX.pseudo; RX.aspB = RX.anaer; RX.legioB = RX.legio; RX.boss = RX.mtb; /* the big ones follow the same rules as the small ones */
const AS = { mrsaB: 'staph', pseudoB: 'pseudo', aspB: 'anaer', legioB: 'legio', boss: 'mtb' };
/* the narrowest good choice: a kill with one of these sheds double antigen */
const FIRST = { viridans: ['pen'], anaer: ['ampsul'], gas: ['pen'], hflu: ['ceftri'], pertussis: ['azi'], mssa: ['cefaz'], myco: ['azi', 'doxy'], legio: ['azi'], pneumo: ['pen'], kleb: ['ceftri'], esbl: ['mero'], staph: ['vanc'], pseudo: ['mero'], mtb: ['ripe'], adeno: [], para: [], rsv: [] };
/* every run is one patient, and the chart changes the best answer */
const PATIENTS = {
  none: { name: '58-year-old man', chart: 'No drug allergies. Normal ECG.', first: {}, harm: {} },
  pcn: { name: '46-year-old woman', chart: 'Anaphylaxis to penicillin last year.', first: { viridans: ['cefaz', 'clin'], gas: ['clin'], anaer: ['clin'], pneumo: ['ceftri'] }, harm: { pen: 1.4, ampsul: 1.4 }, say: { pen: 'Penicillin allergy: every dose lowers Immunity', ampsul: 'Penicillin allergy: ampicillin-sulbactam is one too, so every dose lowers Immunity' } },
  qt: { name: '71-year-old man', chart: 'Long QT on his ECG. No allergies.', first: { myco: ['doxy'], legio: ['doxy'] }, harm: { azi: 1 }, say: { azi: 'Long QT: azithromycin prolongs it more, so every dose lowers Immunity' } }
};
const firstFor = (k, pt) => { const kind = AS[k] || k; return (PATIENTS[pt] && PATIENTS[pt].first[kind]) || FIRST[kind]; };

/* one line from the chart before each area. It never names the drug */
const CHARTS = {
  mouth: { t: 'Mouth', c: 'Heavy plaque on the molars and swollen, foul-smelling gums. Gram stain: gram-positive cocci in chains, plus slender gram-negative rods that only grew without oxygen.' },
  pharynx: { t: 'Pharynx', c: 'Fever and white exudate on both tonsils. The rapid strep test is positive. A cousin with pink eye and a runny nose also visited.' },
  larynx: { t: 'Larynx', c: 'Drooling, muffled voice, sitting bolt upright. Never vaccinated. Gram stain: small gram-negative coccobacilli that make beta-lactamase. A barking cough started just below the cords.' },
  trachea: { t: 'Trachea', c: 'Two weeks of coughing fits that end in vomiting. After a bout of flu, thick pus now lines the tracheal wall. That culture grew S. aureus, mecA negative.' },
  bronchus: { t: 'Main bronchi', c: 'A COPD flare with green sputum. Gram stain shows two things: tiny gram-negative coccobacilli, and lancet-shaped gram-positive diplococci sensitive to penicillin.' },
  bronchiole: { t: 'Bronchioles', c: 'Dry cough for two weeks and a patchy X-ray that looks worse than the patient. He also just left a hotel where two guests now have pneumonia and diarrhea. Gram stain: no organisms seen. The baby at home is wheezing.' },
  sac: { t: 'Alveoli', c: 'Rusty sputum from the lower lobes: lancet-shaped diplococci, sensitive to penicillin. A second lower-lobe rod grew only on charcoal yeast extract. Thick, dark red sputum from the upper lobes: an encapsulated gram-negative rod. One upper-lobe strain makes an ESBL. Something larger waits at the end of each lobe.' },
  abscess: { t: 'TB effusion', c: 'Close contact with active TB two months ago. CT: a lower-lobe lesion, swollen hilar nodes on the same side, and a large pleural effusion. The fluid is an exudate full of lymphocytes, with high adenosine deaminase. Acid-fast stain: red rods that shrug off every vial so far. This is primary TB, which favors the lower lungs. Reactivation favors the upper lobes.' }
};

/* the cheat sheet: an entry opens once you have cleared that microbe */
const CHEAT = {
  viridans: { g: 'Gram-positive cocci in chains', w: 'Dental plaque', best: 'Penicillin G', also: 'Cefazolin, ceftriaxone, vancomycin', no: 'Macrolides and doxycycline are unreliable' },
  anaer: { g: 'Slender gram-negative anaerobic rods', w: 'Gum line. Aspirated, they cause lung abscess', best: 'Ampicillin-sulbactam', also: 'Clindamycin, meropenem', no: 'Cefazolin and vancomycin do not cover them' },
  gas: { g: 'Gram-positive cocci in chains', w: 'Tonsils', best: 'Penicillin', also: 'Clindamycin if penicillin caused anaphylaxis', no: 'Doxycycline is unreliable' },
  adeno: { g: 'Virus, no envelope', w: 'Pharynx and eyes', best: 'No antibiotic. Supportive care', also: '', no: 'Every antibiotic' },
  hflu: { g: 'Small gram-negative coccobacillus', w: 'Epiglottis and bronchi', best: 'Ceftriaxone', also: 'Ampicillin-sulbactam in milder disease', no: 'Penicillin: many strains make beta-lactamase' },
  para: { g: 'Enveloped RNA virus', w: 'Just below the vocal cords (croup)', best: 'No antibiotic. Dexamethasone, plus nebulized epinephrine if severe', also: '', no: 'Every antibiotic' },
  pertussis: { g: 'Gram-negative coccobacillus', w: 'Ciliated cells of the trachea', best: 'Azithromycin', also: 'TMP-SMX if macrolides are not an option', no: 'Beta-lactams' },
  mssa: { g: 'Gram-positive cocci in clusters, mecA negative', w: 'Tracheitis after flu, lung cavities', best: 'Cefazolin or nafcillin', also: 'Ampicillin-sulbactam', no: 'Vancomycin works, but less well than cefazolin' },
  myco: { g: 'No cell wall, so nothing on Gram stain', w: 'Bronchioles', best: 'Azithromycin or doxycycline', also: '', no: 'Every beta-lactam and vancomycin: no wall to attack' },
  legio: { g: 'Gram-negative rod that stains poorly. One polar flagellum', w: 'Hotel and hospital water, then the lower lobes', best: 'Azithromycin or levofloxacin', also: 'Doxycycline', no: 'Beta-lactams: it hides inside macrophages' },
  rsv: { g: 'Enveloped RNA virus', w: 'Bronchioles', best: 'No antibiotic. Supportive care', also: '', no: 'Every antibiotic' },
  pneumo: { g: 'Lancet-shaped gram-positive diplococci', w: 'Bronchi and alveoli', best: 'Penicillin if susceptible', also: 'Ceftriaxone if penicillin-resistant', no: 'Azithromycin alone: resistance is common' },
  kleb: { g: 'Encapsulated gram-negative rod', w: 'Often the upper lobes', best: 'Ceftriaxone if susceptible', also: 'Meropenem, but save it', no: 'Vancomycin, clindamycin, macrolides' },
  esbl: { g: 'Gram-negative rod that makes an ESBL', w: 'Alveoli', best: 'Meropenem', also: '', no: 'Ceftriaxone: the enzyme destroys it' },
  staph: { g: 'Gram-positive cocci in clusters, mecA positive', w: 'Necrotizing pneumonia, abscess', best: 'Vancomycin or linezolid', also: '', no: 'Beta-lactams here: altered PBP2a. Daptomycin: surfactant inactivates it' },
  pseudo: { g: 'Gram-negative rod, oxidase positive, blue-green pigment, grape-like smell', w: 'Ventilators, cystic fibrosis, bronchiectasis', best: 'Cefepime or piperacillin-tazobactam. Meropenem is the one you carry', also: 'Ceftazidime, aztreonam, ciprofloxacin', no: 'Ceftriaxone and ertapenem both miss it' },
  mtb: { g: 'Acid-fast rod with a waxy mycolic acid wall. Grows in cords', w: 'Primary TB: middle and lower lungs with hilar nodes. Reactivation: upper lobes', best: 'RIPE: rifampin, isoniazid, pyrazinamide and ethambutol for 2 months, then rifampin and isoniazid for 4', also: '', no: 'Any single drug: resistance follows fast' }
};

/* original questions, written for this game. a = index of the right answer */
const QS = [
  { id: 'gas', q: 'A 24-year-old has fever, tonsillar exudate, tender anterior neck nodes and no cough. The rapid strep test is positive. He has no allergies. What is the best treatment?', o: ['Penicillin V', 'Azithromycin', 'Doxycycline', 'Ceftriaxone'], a: 0, w: 'Group A strep has no documented penicillin resistance, so the narrow drug is first choice. Macrolide resistance is well known, and broader drugs add harm without benefit.', s: 'CDC; IDSA' },
  { id: 'mssa', q: 'A 63-year-old with S. aureus bacteremia is improving on vancomycin. Cultures return methicillin-susceptible. He has no allergies. What is the next step?', o: ['Continue vancomycin', 'Switch to cefazolin', 'Switch to daptomycin', 'Add rifampin'], a: 1, w: 'For MSSA, cefazolin or nafcillin beats vancomycin. In one cohort, patients moved from vancomycin to a beta-lactam died less often than those left on it.', s: 'BMC Infect Dis 2011;11:279' },
  { id: 'dapto', q: 'A ventilated patient has MRSA pneumonia. Which drug should be avoided because the lung inactivates it?', o: ['Vancomycin', 'Linezolid', 'Daptomycin', 'Ceftaroline'], a: 2, w: 'Pulmonary surfactant binds and inactivates daptomycin. Vancomycin or linezolid is the usual choice for MRSA pneumonia.', s: 'Merck Manual; J Infect Dis 2005;191:2149' },
  { id: 'myco', q: 'A 20-year-old in a dormitory has two weeks of dry cough, low fever and patchy infiltrates. Amoxicillin has not helped. Why did it fail?', o: ['The organism makes an ESBL', 'The organism has no cell wall', 'The organism has altered PBP2a', 'The drug does not reach the lung'], a: 1, w: 'This is Mycoplasma pneumoniae. It has no cell wall, so beta-lactams have no target. Use a macrolide or doxycycline.', s: 'CDC' },
  { id: 'abscess', q: 'A 55-year-old with alcohol use disorder and poor dentition has weeks of fever, foul-smelling sputum and a cavity with an air-fluid level in the right lower lobe. What is the best initial therapy?', o: ['Metronidazole alone', 'Vancomycin', 'Ampicillin-sulbactam', 'Azithromycin'], a: 2, w: 'Aspirated mouth anaerobes and streptococci cause most lung abscesses. A beta-lactam with a beta-lactamase inhibitor covers both. Metronidazole alone misses the microaerophilic streptococci.', s: 'Merck Manual; StatPearls' },
  { id: 'esbl', q: 'A 70-year-old in septic shock grows ESBL-producing Klebsiella from blood. What is the preferred drug?', o: ['Ceftriaxone', 'Meropenem', 'Cefepime', 'Ampicillin-sulbactam'], a: 1, w: 'ESBLs break down ceftriaxone and make cefepime unreliable. A carbapenem is preferred for serious ESBL infection.', s: 'IDSA AMR guidance' },
  { id: 'qt', q: 'A 74-year-old with a QTc of 510 ms has mild community-acquired pneumonia. You want atypical coverage. Which drug is the safest choice for his heart rhythm?', o: ['Azithromycin', 'Levofloxacin', 'Clarithromycin', 'Doxycycline'], a: 3, w: 'Macrolides and fluoroquinolones can prolong the QT interval and cause torsades. Doxycycline covers atypicals without that warning.', s: 'FDA safety communication 2013' },
  { id: 'pert', q: 'A nurse in her third trimester lives with a son who has PCR-confirmed pertussis. She feels well. What should she receive?', o: ['Observation only', 'Azithromycin now', 'Amoxicillin now', 'Pertussis immune globulin'], a: 1, w: 'Household contacts should get postexposure prophylaxis, above all women in the third trimester and infants. A macrolide is the drug of choice.', s: 'CDC' },
  { id: 'ie', q: 'Which patient needs antibiotic prophylaxis before a tooth extraction?', o: ['Mitral valve prolapse', 'Prosthetic aortic valve', 'Total knee replacement', 'Coronary stent placed last year'], a: 1, w: 'Prophylaxis is kept for the highest-risk hearts: prosthetic valves, prior endocarditis, certain congenital disease, and some transplant recipients. The usual dose is amoxicillin 2 g.', s: 'AHA 2021' },
  { id: 'cdiff', q: 'After a course of clindamycin, a 68-year-old has 8 watery stools a day. The C. difficile toxin is positive. This is the first episode. What is the preferred drug?', o: ['IV vancomycin', 'Oral metronidazole', 'Oral fidaxomicin', 'Loperamide'], a: 2, w: 'Fidaxomicin is preferred for a first episode because it lowers recurrence. Oral vancomycin is an acceptable alternative. IV vancomycin does not reach the colon.', s: 'IDSA/SHEA 2021' },
  { id: 'legio', q: 'Four days after a hotel stay, a 61-year-old smoker has high fever, diarrhea, confusion and a sodium of 126. The X-ray shows lobar consolidation. Which test best confirms the likely cause quickly?', o: ['Cold agglutinins', 'Urine antigen', 'Serum galactomannan', 'Acid-fast sputum smear'], a: 1, w: 'This is Legionella. The urine antigen is fast and specific but finds only serogroup 1, so send a respiratory sample too. Treat with levofloxacin or azithromycin.', s: 'CDC; Merck Manual' },
  { id: 'pcn', q: 'A patient with MSSA endocarditis had anaphylaxis to penicillin five years ago. Which beta-lactam can he receive with very low risk of cross-reaction?', o: ['Nafcillin', 'Ampicillin', 'Cefazolin', 'Piperacillin-tazobactam'], a: 2, w: 'Cross-reactivity follows the side chains. Cefazolin shares none with penicillin, so it can be given even after penicillin anaphylaxis.', s: 'Drug allergy practice parameter 2022' },
  { id: 'viral', q: 'A 30-year-old has sore throat, runny nose, cough and red eyes for two days. The exam shows no exudate. What is the best next step?', o: ['Rapid strep test', 'Throat culture', 'Supportive care only', 'Empiric amoxicillin'], a: 2, w: 'Clear viral features such as cough, runny nose and conjunctivitis make strep testing unnecessary. Adenovirus often does this.', s: 'CDC' },
  { id: 'cap', q: 'A 66-year-old is admitted to the ward with nonsevere community-acquired pneumonia. She has no risk factors for MRSA or Pseudomonas. Which regimen is recommended?', o: ['Azithromycin alone', 'Ceftriaxone plus azithromycin', 'Vancomycin plus cefepime', 'Ciprofloxacin alone'], a: 1, w: 'Ward patients get a beta-lactam plus a macrolide, or a respiratory fluoroquinolone alone. Macrolide monotherapy fails too often against resistant pneumococcus.', s: 'ATS/IDSA 2019' },
  { id: 'hflu', q: 'H. influenzae from an adult with epiglottitis is resistant to ampicillin. What is the most common mechanism?', o: ['Beta-lactamase', 'Loss of the cell wall', 'Altered D-Ala-D-Ala', 'Ribosomal methylation'], a: 0, w: 'Many strains make a TEM-type beta-lactamase. Ceftriaxone resists it, which is why it is used for invasive disease.', s: 'J Clin Microbiol 2005; Merck Manual' },
  { id: 'inh', q: 'Two months into treatment for active TB, a 45-year-old has numb, tingling feet. Which addition to his regimen would have prevented this?', o: ['Folate', 'Pyridoxine', 'Thiamine', 'Vitamin K'], a: 1, w: 'Isoniazid depletes vitamin B6 and causes a peripheral neuropathy. Pyridoxine is given with it to people at risk, such as those with diabetes, alcohol use, pregnancy or poor nutrition.', s: 'CDC; ATS/CDC/IDSA 2016' },
  { id: 'emb', q: 'A patient on RIPE therapy says red traffic lights look washed out. Which drug is the likely cause?', o: ['Rifampin', 'Isoniazid', 'Pyrazinamide', 'Ethambutol'], a: 3, w: 'Ethambutol can cause optic neuritis. Loss of red-green color vision often comes first, so vision is checked before and during treatment.', s: 'CDC; ATS/CDC/IDSA 2016' },
  { id: 'psa', q: 'A ventilated patient grows Pseudomonas aeruginosa from a tracheal aspirate. Which drug has no useful activity against it?', o: ['Cefepime', 'Ceftriaxone', 'Piperacillin-tazobactam', 'Meropenem'], a: 1, w: 'Ceftriaxone does not cover Pseudomonas. Cefepime, ceftazidime, piperacillin-tazobactam and meropenem do. Ertapenem is the carbapenem that misses it.', s: 'IDSA AMR guidance' },
  { id: 'ghon', q: 'A child who lives with a relative with active TB has a small lower-lobe lesion and swollen hilar nodes on the same side. What does this pattern suggest?', o: ['Primary TB', 'Reactivation TB', 'Lung abscess from aspiration', 'Allergic aspergillosis'], a: 0, w: 'A lesion in the middle or lower lung with hilar nodes on the same side is the Ghon complex of primary TB. Reactivation usually cavitates in the upper lobes.', s: 'Merck Manual; StatPearls' }
];
const api = { RIPE, AS, VIALS, DRUG, RX, FIRST, PATIENTS, firstFor, CHARTS, CHEAT, QS };
if (typeof module !== 'undefined') module.exports = api; else root.Med = api;
})(typeof window !== 'undefined' ? window : globalThis);
