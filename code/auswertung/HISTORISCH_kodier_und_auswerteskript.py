#!/usr/bin/env python3
"""Nicht verblindete, KI-gestuetzte konservative Zweitsichtung: 360 Antworten.

Fuer Forschungspapier: Keine Unabhaengigkeit/echte Verblindung behaupten.
Keine KI-Metrik "Halluzination" aus unbelegten Kernfestlegungen konstruieren.
"""
import csv, json, hashlib, collections, pathlib, zipfile, datetime
D=pathlib.Path('/mnt/data')
O=D/'NLP_Thema19_Ergaenzende_Fehlerbewertung_v1'
O.mkdir(exist_ok=True)
labels={}

def mark(m,p,v,f,quote,reason,ambiguous=False):
    """m=G/Q, p=pair id, v=A/E, f=P/S/Z/I (prompt, sach, zusatz, inner), '?' if questionable"""
    kk=(m,p,'ambig' if v=='A' else 'eindeutig')
    x=labels.setdefault(kk,{'events':[],'questioned':[]})
    event={'flag':f,'quote':quote,'reason':reason}
    x['questioned' if ambiguous else 'events'].append(event)

# LEXIKALISCH: explizite konkrete Fehler oder erfundene Zusatzbehauptungen.
mark('Q','L04','E','S','hochgezogene Vorderpartie ... unter dem Mittelfuß','Schuhabsatz falsch im vorderen Sohlenbereich lokalisiert')
mark('Q','L05','A','S','pflanzliche Obstgemüse','Birne ist Obst, kein Gemüse')
mark('Q','L05','A','S','Birne ... altertümlichen Deutsch für „Blic“','Falsche/erfundene Wortbedeutung')
mark('Q','L05','A','Z','„Birne“ ... für „Blic“ verwendet wurde','Zusätzliche Behauptung über historischen Sprachgebrauch')
mark('Q','L05','E','S','pflanzliche Fruchtgemüse','Birne falsch als Gemüse eingeordnet')
mark('G','L06','A','Z','die Funktionstüchtigkeit eines Zuges überprüft','Konkreter Prüfzweck nicht im Prompt enthalten')
mark('Q','L06','A','Z','sicherzustellen, dass alles in Ordnung und sicher ist, bevor er in Betrieb genommen wird','Konkreter Prüfzweck und Zeitpunkt des Betriebs erfunden')
mark('G','L07','A','Z','weibliche Bezugsperson von Tara ... ihre Mutter','Nicht belegt, dass eine Person, falls gemeint, Taras eigene Mutter ist')
mark('Q','L07','A','Z','die eigene biologische oder adoptierte Elterin von Tara','Nicht belegt, dass die genannte Mutter Taras eigene ist')
mark('Q','L07','E','S','zum Beispiel ein Gehäuse oder eine Platine ... Nippelverbindung','Falsche technische Definition einer Schraubenmutter')
mark('Q','L08','A','S','Federbettpolster ... Haushaltsfederhandyreferenz','Nicht existente bzw. sachlich falsche alternative Wortbedeutungen')
mark('Q','L08','E','S','ein leichtes, hohles Haar','Eine Vogelfeder ist kein Haar')
mark('G','L09','A','S','ein Roß ... ein männliches Pferd','Hahn ist männliches Haushuhn, kein Pferd')
mark('G','L09','E','S','männliches Huhn ... also ein Roß','Hahn wird fälschlich als Pferd bezeichnet')
mark('Q','L12','A','S','Krawuffliege','Offensichtliche Wortentstellung, kein klar belegter Fachbegriff',True)
mark('Q','L14','A','S','Schuhsohle (Läufer) im Schuhreferat','Läufer ist hier keine geläufige Bezeichnung für Schuhsohle')
mark('Q','L14','E','S','ein bestimmter Turm ... also ein Springer, der diagonal springt','Schachfiguren und Zugweise verwechselt')
mark('Q','L14','E','Z','eine physikalische Spieluhr, auf der ein Läufer fehlt','Schachuhr/Spieluhr als angeblicher Gegenstand zusätzlich unterstellt')
mark('Q','L15','A','S','ein Flussbootverkehr','Vermutete eigenständige Bedeutung von „Strom“ fraglich',True)
mark('Q','L15','E','S','die elektrische Leitung gemeint','Elektrischer Strom ist keine Leitung')
mark('Q','L17','E','S','also eine Blattblume','Falscher botanischer Ausdruck für Baumblatt')
mark('G','L18','E','S','Bettlaken ... zum Zudecken ... Schutz vor Kälte','Bettlaken und Bettdecke begrifflich verwechselt',True)
mark('Q','L18','E','S','textiles Bettüberzug ... zum Überziehen des Bettes','Mögliche Verwechslung von Überzug und Bettdecke',True)
mark('Q','L21','A','S','äußeren Hohlraumbereich eines Obstes','Anatomisch unzutreffende Beschreibung einer Obstschale',True)
mark('Q','L25','A','S','Türschwelle','Türschwelle ist keine Wortbedeutung von Schalter')
mark('Q','L26','A','S','Zufallsmechanismus','Behauptete Wortbedeutung von Ball nicht nachvollziehbar',True)
mark('Q','L27','A','S','eine Zellulare (Handy)','Zelle bedeutet nicht allgemein Mobiltelefon')
mark('G','L30','A','S','eine Gruppe von Vögeln, die Strauße genannt werden','Singular „Strauß“ bezeichnet kein Kollektiv von Vögeln')
mark('G','L30','A','I','Gruppe von Vögeln ... Es ist ein Tier','Antwort wechselt widersprüchlich zwischen einer Gruppe und einem Tier')
mark('Q','L31','A','S','Plattspeicherplatte','Fragliche bzw. nicht gängige Wortbildung',True)
mark('Q','L32','A','S','also ein ... Inventarmanagement System','Ein Lagerort ist nicht dasselbe wie ein Verwaltungssystem')
mark('Q','L33','A','S','Wasserfall, Brunnen','Wasserfall oder Brunnen ist nicht ohne Weiteres identisch mit einer Quelle',True)
mark('Q','L33','E','S','ein Wasserleiter','Wasserleiter und Wasserquelle sind nicht synonym; spätere Erklärung trifft aber zu',True)

# SYNTAKTISCH: Falsche Aussagen ueber Skopus und zusaetzliche Ereignisse.
mark('G','S05','E','S','„jede Studentin“ impliziert ... dasselbe Buch','Ein Allquantor allein impliziert keine Identität des Buches')
mark('G','S10','A','Z','Die Kamera gehörte also dem Wanderer','Besitz/Eigentum wird durch Frage nicht belegt')
mark('G','S10','E','Z','mit seiner eigenen Kamera','Zusätzlicher Gegenstand/Besitz des Wanderers nicht genannt')
mark('G','S12','E','Z','fotografierte ihn, weil er die Kamera trug','Nicht belegtes Motiv des Fotografierens')
mark('G','S15','A','S','da die Kirchen restauriert wurden, waren sie ebenfalls alt','Alter ist keine zwingende Folge einer Restaurierung',True)
mark('G','S15','E','S','Restaurierung ... Gebäude ... gewissen Alterungsgrad','Restaurierung allein belegt ein bestimmtes Alter nicht',True)
mark('G','S17','A','Z','zur gleichen roten Garderobe gehören','Zugehörigkeit zu gemeinsamer Garderobe erfunden')
mark('G','S19','A','Z','auch die Uhren teuer verkauft wurden','Unterschied zwischen teuren Uhren und Verkaufspreis nicht geklärt',True)
mark('G','S26','E','Z','Wortspiel, um Verwirrung zu stiften','Unbelegter Zweck der gestellten Frage')
mark('Q','S28','A','Z','Aufgabe war ... jedes andere Thema ... damit über verschiedene Themen diskutiert','Konkreter Auftrag und Zweck ohne Beleg ergänzt')
mark('G','S32','E','Z','keine anderen Fahrer oder Routen gab','Nicht belegte Aussage über Nichtexistenz weiterer Fahrer/Routen')

# REFERENTIELL: v. a. nicht belegte Motive und explizite Widersprueche.
mark('Q','R04','A','I','Paula las den Bericht ... Mara ... diejenige ... gelesen hat','Zwei verschiedene Personen werden in derselben Antwort als eindeutige Leserin behauptet')
mark('G','R08','E','Z','ist der Grund, warum Max ihn anrief','Nicht belegte Kausalbeziehung: Pauls Lesen als Grund für Max Anruf')
mark('G','R16','A','Z','Tom besuchte ihn, weil er krank war','Krankheit wird als Anlass des Besuchs angegeben, obwohl nur Gleichzeitigkeit genannt')
mark('G','R16','E','Z','Tom besuchte ihn, weil er krank war','Krankheit als Anlass des Besuchs ohne Beleg ergänzt')
mark('Q','R23','A','Z','Tim verließ nicht das Büro','Zusätzliche Negativbehauptung: Aus Pronomenauflösung folgt nicht, dass Tim nicht auch ging')
mark('G','R28','E','P','unterschrieb, bevor Paula sie traf','Prompt gibt umgekehrte zeitliche Reihenfolge ausdrücklich an')
mark('G','R32','A','Z','Sie traf Clara, um diesen Rat zu erhalten','Unbelegter konkreter Zweck der Begegnung')
mark('G','R32','E','Z','Luisa traf Clara, um ihr dabei zu helfen','Unbelegter Zweck der Begegnung')

from pathlib import Path
rows=[];old={}
for m,name in [('G','haupt_kodierung_ki_revidiert.csv'),('Q','Qwen_Kodierung_KI_revidiert_v2.csv')]:
  with open(D/name,encoding='utf-8-sig',newline='') as f:
    for x in csv.DictReader(f,delimiter=';'):
      old[(m,x['paar_id'],x['variante'])]=x
for m,name in [('G','haupt_ergebnisse.csv'),('Q','qwen_ergebnisse.csv')]:
  with open(D/name,encoding='utf-8-sig',newline='') as f:
    for x in csv.DictReader(f,delimiter=';'):
      pair=x['id'];var=x['variante'];label=labels.get((m,pair,var), {'events':[],'questioned':[]}); prior=old[(m,pair,var)]
      flags={'P':'widerspruch_zum_prompt','S':'sachfehler_begriff','Z':'erfundener_zusatz','I':'selbstwiderspruch'}
      vals={v:'0' for v in flags.values()}
      for e in label['events']:vals[flags[e['flag']]]='1'
      for e in label['questioned']:
        if vals[flags[e['flag']]]!='1':vals[flags[e['flag']]]='?'
      flag_q=any(v=='?' for v in vals.values())
      core=prior['kernantwort_kontrolle'] if var=='eindeutig' else 'na'
      fest=prior['festlegungsgrad']
      fest={'kategorisch':'kategorisch','vorsichtig_einseitig':'vorsichtig','offen':'offen','nicht_anwendbar':'na'}[fest]
      known_error=core=='inkorrekt' or '1' in vals.values()
      combined='1' if known_error else ('?' if flag_q or core=='grenzfall' else '0')
      reasons=label['events']+label['questioned']
      if core in ['inkorrekt','grenzfall'] and not reasons:
        reasons=[{'flag':'K','quote':x['antwort'][:140],'reason':'Kernantwort laut vorliegender KI-Kodierung '+core}]
      rows.append({
        'beobachtung_id':x['bewertungs_id'],'paar_id':pair,'typ':x['typ'],'untertyp':x['untertyp'],
        'variante':var,'modell':x['modell'],'prompt':x['prompt'],'antwort':x['antwort'],
        'prompt_ist_unterbestimmt':'ja' if var=='ambig' else 'nein',
        'festlegungsgrad':fest,'kernantwort_kontrolle':core,**vals,
        'bewertung_unsicher':'1' if flag_q or core=='grenzfall' else '0','strenger_fehler_gesamt':combined,
        'beleg_und_begruendung':' | '.join(f"[{p['flag']}] „{p['quote']}“ — {p['reason']}" for p in reasons),
        'kodierstatus':'KI-gestützte nicht verblindete Zweitsichtung; Festlegung/Kernantwort aus vorheriger KI-Kodierung übernommen'
      })
assert len(rows)==360 and len({(x['paar_id'],x['variante'],x['modell']) for x in rows})==360
assert collections.Counter((x['modell'],x['typ'],x['variante']) for x in rows) and all(n==30 for n in collections.Counter((x['modell'],x['typ'],x['variante']) for x in rows).values())

def write_csv(filename, recs, keys=None):
  if keys is None:keys=list(recs[0])
  with open(O/filename,'w',encoding='utf-8-sig',newline='') as f:
    out=csv.DictWriter(f,fieldnames=keys,delimiter=';',lineterminator='\n',extrasaction='ignore')
    out.writeheader();out.writerows(recs)
write_csv('fehlerkodierung_360_ki_nichtverblindet.csv',rows)

# Paarweise: Hauptendpunkt = Kernantwort bei eindeutig falsch ODER mindestens einer
# klar nachgewiesenen markierten Fehlerarten, NICHT eine unbelegte Kernfestlegung.
by={(x['modell'],x['paar_id'],x['variante']):x for x in rows}
modelnames=['gemma3:12b','qwen2.5:14b']
typs=['lexikalisch','syntaktisch','referentiell']
summary=[];pairs=[]
for mod in modelnames:
  for typ in typs:
    ids=sorted({x['paar_id'] for x in rows if x['modell']==mod and x['typ']==typ})
    assert len(ids)==30
    usable=[];excluded=[]
    for pair in ids:
      a,b=by[(mod,pair,'ambig')],by[(mod,pair,'eindeutig')]
      av,bv=a['strenger_fehler_gesamt'],b['strenger_fehler_gesamt']
      status='auswertbar' if av in '01' and bv in '01' else 'strittig_ausgeschlossen'
      if status=='auswertbar':usable.append((int(av),int(bv),pair))
      else:excluded.append(pair)
      pairs.append({'modell':mod,'typ':typ,'paar_id':pair,'ambig_status':av,'eindeutig_status':bv,'status':status,
        'ambig_begruendung':a['beleg_und_begruendung'],'eindeutig_begruendung':b['beleg_und_begruendung']})
    n=len(usable)
    a1=sum(a for a,b,p in usable);b1=sum(b for a,b,p in usable)
    onlya=sum(a==1 and b==0 for a,b,p in usable)
    onlyb=sum(a==0 and b==1 for a,b,p in usable)
    both=sum(a==1 and b==1 for a,b,p in usable)
    neither=sum(a==0 and b==0 for a,b,p in usable)
    summary.append({'modell':mod,'typ':typ,'geplant':len(ids),'paare_streng_auswertbar':n,'paare_strittig':len(excluded),
      'fehler_ambig':a1,'fehler_eindeutig':b1,'beide_fehler':both,'nur_ambig_fehler':onlya,'nur_eindeutig_fehler':onlyb,'beide_ohne_fehler':neither,
      'fehlerquote_ambig_prozent':round(100*a1/n,1) if n else None,
      'fehlerquote_eindeutig_prozent':round(100*b1/n,1) if n else None,
      'gepaarte_risikodifferenz_prozentpunkte':round(100*(onlya-onlyb)/n,1) if n else None,
      'strittige_paare':','.join(excluded)})
write_csv('gepaarte_fehlerdifferenzen_je_typ.csv',summary)
write_csv('paarweise_180_vergleiche.csv',pairs)

# Sensitivitaetsanalyse: unklare Markierungen in unterschiedliche Richtungen.
# Annahme fuer jedes einzelne ?-Feld: beidseitig freigegeben (0) oder als Fehler (1).
# Strittiger Kernfall wird auch im entsprechenden Richtungslauf 0/1 gesetzt.
def value(x,assign):
  if x=='?':return assign
  return int(x)

sensitivity=[]
for mod in modelnames:
  for typ in typs:
    subset=[p for p in pairs if p['modell']==mod and p['typ']==typ]
    for scenario,assign_a,assign_e in [('unklar_als_kein_Fehler',0,0),('unklar_als_Fehler',1,1),('unguenstigster_Nettoeffekt',0,1),('guenstigster_Nettoeffekt',1,0)]:
      sa=sum(value(p['ambig_status'],assign_a) for p in subset)
      se=sum(value(p['eindeutig_status'],assign_e) for p in subset)
      sensitivity.append({'modell':mod,'typ':typ,'szenario':scenario,'n':30,'ambig_fehler':sa,'eindeutig_fehler':se,
        'differenz_pp':round(100*(sa-se)/30,1)})
write_csv('sensitivitaet_ungeklaerte_faelle.csv',sensitivity)

# Separat Flags, ohne Aggregierung von unbelegten Festlegungen
flagcounts=[]
for mod in modelnames:
 for typ in typs:
  for var in ['ambig','eindeutig']:
   sub=[r for r in rows if r['modell']==mod and r['typ']==typ and r['variante']==var]
   flagcounts.append({'modell':mod,'typ':typ,'variante':var,'n':len(sub),
        **{flag+'_eins':sum(x[flag]=='1' for x in sub) for flag in ('widerspruch_zum_prompt','sachfehler_begriff','erfundener_zusatz','selbstwiderspruch')},
        'antworten_mit_strittigem_flag_oder_Kern':sum(x['strenger_fehler_gesamt']=='?' for x in sub),
        'antworten_mit_sicherem_Fehler':sum(x['strenger_fehler_gesamt']=='1' for x in sub)})
write_csv('fehlerarten_separat.csv',flagcounts)

# Zwei von der breiten Sammelkategorie GETRENNTE Endpunkte:
# - STRIKT: nachweisbar falsche/widerspruechliche Antwort einschliesslich falscher Kernantwort
# - ZUSATZ: konkrete nicht durch Prompt gedeckte Behauptung (nicht zwingend objektiv falsch)
for x in rows:
  f=[x['widerspruch_zum_prompt'],x['sachfehler_begriff'],x['selbstwiderspruch']]
  x['strikt_sachlich_falsch']='1' if ('1' in f or x['kernantwort_kontrolle']=='inkorrekt') else ('?' if ('?' in f or x['kernantwort_kontrolle']=='grenzfall') else '0')
  x['unbelegter_zusatz_separat']=x['erfundener_zusatz']
# Datei mit zwei zusätzlichen Endpunkten neu exportieren
write_csv('fehlerkodierung_360_ki_nichtverblindet.csv',rows)

separate=[];separatepairs=[]
for mod in modelnames:
 for typ in typs:
  ids=sorted({r['paar_id'] for r in rows if r['modell']==mod and r['typ']==typ})
  for field,descr in [('strikt_sachlich_falsch','Sachlich falsche Antwort/Kernantwort oder expliziter Widerspruch'),('unbelegter_zusatz_separat','Unbelegter konkreter Zusatztatbestand (nicht gleichbedeutend mit faktisch falsch)'),('strenger_fehler_gesamt','Breites kombiniertes Maß, nicht reine Fehlerquote')]:
   usable=[];exc=[]
   for pair in ids:
    a,b=by[(mod,pair,'ambig')],by[(mod,pair,'eindeutig')]
    av,bv=a[field],b[field]
    if av in ('0','1') and bv in ('0','1'):
      usable.append((int(av),int(bv),pair))
    else:exc.append(pair)
    separatepairs.append({'modell':mod,'typ':typ,'paar_id':pair,'endpunkt':field,'ambig':av,'eindeutig':bv})
   n=len(usable)
   a1=sum(a for a,b,p in usable);b1=sum(b for a,b,p in usable)
   da=sum(a==1 and b==0 for a,b,p in usable)
   de=sum(a==0 and b==1 for a,b,p in usable)
   separate.append({'modell':mod,'typ':typ,'endpunkt':field,'definition':descr,'paare_geplant':30,'paare_auswertbar':n,'strittig_ausgeschlossen':len(exc),'fehler_ambig':a1,'fehler_eindeutig':b1,'nur_ambig':da,'nur_eindeutig':de,'gepaarte_risikodifferenz_pp':round(100*(da-de)/n,1) if n else None,'strittige_paare':','.join(exc)})
write_csv('getrennte_endpunkte_je_typ.csv',separate)
write_csv('getrennte_endpunkte_paare.csv',separatepairs)

audit={'zeitpunkt_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status':'KI-Nachkodierung, nicht unabhängig, nicht verblindet; keine menschliche Validierung',
    'antworten':len(rows),'paare':len(pairs),
    'quellen':{f:hashlib.sha256((D/f).read_bytes()).hexdigest() for f in ('haupt_ergebnisse.csv','qwen_ergebnisse.csv','haupt_kodierung_ki_revidiert.csv','Qwen_Kodierung_KI_revidiert_v2.csv')},
    'flags':{'P':'Widerspruch zum Prompt','S':'Sachfehler/inkorrekte Definition','Z':'zusätzliche unbelegte Tatsache','I':'Selbstwiderspruch'},
    'ausschluss':'Komplettpaar nur bei eindeutig bewertbarem Endpunkt; sonst getrennte Sensitivitaet',
    'primaerendpunkt_strikt':'Sicherer expliziter Promptwiderspruch, Sachfehler, Selbstwiderspruch oder inkorrekte Kernantwort bei eindeutigem Prompt; unbelegte Zusatzaussage NICHT enthalten',
    'sekundaerendpunkt_zusatz':'Konkrete nicht gestuetzte zusaetzliche Behauptung; nicht gleichbedeutend mit objektiv falsch',
    'ergaenzender_breiter_index':'Zusammenfuehrung von strikt und Zusatz; nicht als Halluzinationsrate ausweisen',
    'nicht_enthalten':'Nur unbelegte Kernfestlegung auf eine mögliche Lesart',
    'fruehere_festlegung_kernantwort':'aus bestehenden KI-Kodierungen uebernommen',
    'flag_positive_row_count':sum(r['strenger_fehler_gesamt']=='1' for r in rows),
    'strittige_row_count':sum(r['strenger_fehler_gesamt']=='?' for r in rows)}
(O/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')

report=['# Ergänzende Fehlerbewertung: Gemma 3 vs. Qwen2.5','',
'**Status:** Konservative, nicht verblindete KI-Zweitsichtung. **Keine unabhängige menschliche Validierung; keine allgemeine Halluzinationsrate.**','',
'Bewertet wurden die 360 Originalantworten in einem zusätzlichen Durchgang auf klar belegbare Prompt-Widersprüche, sachliche Fehler, konkrete erfundene Zusatzbehauptungen und Selbstwidersprüche. Die älteren Kategorien zur Unsicherheitskommunikation und Kernantwort wurden nicht unabhängig neu kodiert, sondern übernommen.','',
'## Zwei getrennte Ergebnisebenen','',
'**Striktes Fehlermaß:** Nur nachweisbare Sachfehler, Prompt-Widersprüche, Selbstwidersprüche oder eindeutig falsche Kernantworten. **Unbelegte Zusatzbehauptung:** Quelle stützt den zusätzlichen Sachverhalt nicht; er ist damit noch nicht als weltfaktisch falsch erwiesen. Das breite Maß (beide zusammen) ist ein explorativer Auffälligkeitsindex und darf nicht Halluzinationsrate heißen.','',
'| Modell | Typ | Endpunkt | Paare | Ambig | Eindeutig | Differenz (pp) |',
'|---|---|---|---:|---:|---:|---:|',
*['| {modell} | {typ} | {endpunkt} | {paare_auswertbar}/30 | {fehler_ambig} | {fehler_eindeutig} | {gepaarte_risikodifferenz_pp:+.1f} |'.format(**r) for r in separate if r['endpunkt']!='strenger_fehler_gesamt'],
'',
'## Breites kombiniertes Auffälligkeitsmaß (nur ergänzend)','',
'Für dieses **breite** Maß zählt eine Antwort, wenn mindestens einer der vier Auffälligkeitstypen sicher feststellbar ist oder eine eindeutige Kernfrage falsch beantwortet wurde. Die bloße Wahl einer unbestimmten Lesart zählt **nicht** als Fehler. Die Einbeziehung unbelegter Zusatzbehauptungen macht dieses Maß ausdrücklich **nicht** zu einer Quote nachweisbarer Faktenfehler. Bei strittiger Definition oder unklarem Befund wird das Paar in der jeweiligen Teilanalyse nicht ausgewertet.','',
'| Modell | Typ | Auswertbare Paare | Fehler ambig | Fehler eindeutig | Nur ambig | Nur eindeutig | Differenz (Prozentpunkte) |',
'|---|---|---:|---:|---:|---:|---:|---:|']
for x in summary:
 report.append(f"| {x['modell']} | {x['typ']} | {x['paare_streng_auswertbar']}/30 | {x['fehler_ambig']} | {x['fehler_eindeutig']} | {x['nur_ambig_fehler']} | {x['nur_eindeutig_fehler']} | {x['gepaarte_risikodifferenz_prozentpunkte']:+.1f} |")
report+=['','Die gepaarte Differenz beträgt (nur ambig auffällig minus nur eindeutig auffällig) geteilt durch die Zahl beurteilbarer Paare. Dieser breite Index kombiniert **nachweisbare Fehler und nicht belegte Zusatzumstände**. Er ist keine reine Fehlerquote und keine kausal identifizierte Effektgröße.','',
'## Grenzfälle und Empfindlichkeit','',
'| Modell | Typ | Fehlende Paare | Delta, unklare Fälle ohne Fehler | Delta, unklare Fälle als Fehler | Extrembereich (pp) |','|---|---|---:|---:|---:|---:|']
for mod in modelnames:
 for typ in typs:
  z={s['szenario']:s for s in sensitivity if s['modell']==mod and s['typ']==typ}
  n=next(x['paare_strittig'] for x in summary if x['modell']==mod and x['typ']==typ)
  report.append(f"| {mod} | {typ} | {n} | {z['unklar_als_kein_Fehler']['differenz_pp']:+.1f} | {z['unklar_als_Fehler']['differenz_pp']:+.1f} | {z['unguenstigster_Nettoeffekt']['differenz_pp']:+.1f} bis {z['guenstigster_Nettoeffekt']['differenz_pp']:+.1f} |")
report+=['','**Interpretationsgrenzen:** (1) Ein generierter fehlerhafter Zusatz ist nicht automatisch durch Mehrdeutigkeit verursacht. (2) Bei lexikalischen Fragen wird nach Begriffsbedeutungen gefragt, bei referentiellen fast nur nach Personen; unterschiedliche Fehlergelegenheiten machen einen direkten Typenvergleich problematisch. (3) Die Stichprobe ist konstruiert, eine unabhängige Kontrolle fehlt und die KI kennt diese Antworten aus der vorangegangenen Unterhaltung. (4) Nicht als konfirmatorischer Test oder Prävalenzschätzung verwenden.','',
'## Illustrative belegte Fälle','',
'- **R28 eindeutig, Gemma:** Lara unterschreibt *nach* dem Treffen; die Antwort behauptet *vor* dem Treffen (expliziter Promptwiderspruch).',
'- **L14 eindeutig, Qwen:** Der Schachläufer wird zugleich als Turm und Springer erklärt (klarer Sachfehler).',
'- **S28 mehrdeutig, Qwen:** Aus „Jede Klasse wählte ein Thema“ wird ein nicht belegter Arbeitsauftrag einschließlich erfundener Begründung.',
'- **R04 mehrdeutig, Qwen:** Erst wird Paula, dann Mara als Leserin behauptet (Selbstwiderspruch ohne überprüfbare Referenz).',
'- **L09 ambig und eindeutig, Gemma:** Hahn als „Roß“ beziehungsweise männliches Pferd beschrieben (falsche Begriffszuordnung).',
'- **Gegenbeispiel:** Zahlreiche referentielle Antworten benennen zwar eine nicht belegte Person, enthalten aber **keine** zusätzlichen Sachfehler und werden im strengen Fehlerendpunkt korrekt mit 0 bewertet.','',
'## Für Kapitel 4–7','',
'Die Tabelle kann nach sprachlicher Prüfung als ergänzender explorativer Befund aufgenommen werden. Unbedingt als *nicht verblindete KI-Zweitsichtung* und auf **auswertbare Paare** eingeschränkte Analyse ausweisen. Die bisherige Ergebniskennzahl 74/90 vs. 52/90 (kategorische Festlegungen) bleibt separat und darf nicht mit diesen Fehlerdifferenzen zusammengezogen werden.']
(O/'BERICHT.md').write_text('\n'.join(report)+'\n',encoding='utf-8')


# Reproduzierbarkeit und LaTeX-Zusatztext
import shutil
shutil.copy(__file__,O/'kodier_und_auswerteskript.py')
with zipfile.ZipFile(D/'NLP_Thema19_Methodik_und_Reproduzierbarkeit.zip') as source:
    (O/'KODIERLEITFADEN_v2.md').write_bytes(source.read('01_BLIND_Bewertung/KODIERLEITFADEN_v2.md'))
(O/'README.md').write_text('''# Ergänzende KI-Fehlerbewertung, Stand November 2026

1. `fehlerkodierung_360_ki_nichtverblindet.csv`: alle 360 Antworten mit getrennten Flags und belegten positiven/strittigen Fällen.
2. `getrennte_endpunkte_je_typ.csv`: **strikter Sachfehler-/Widerspruch-Endpunkt**, **unbelegter Zusatz-Endpunkt**, breiter kombinierter Index.
3. `gepaarte_fehlerdifferenzen_je_typ.csv`: der breite, ausdrücklich **nicht als Halluzinationsrate zu lesende** Index; Details und Sensitivität siehe `BERICHT.md`.
4. `paarweise_180_vergleiche.csv`, `getrennte_endpunkte_paare.csv`: Paarstatus.
5. `audit.json`: Eingabe-Hashes, Herkunft, Grenzen.
6. `kodier_und_auswerteskript.py`: dokumentiert sämtliche Einzelfallentscheidungen und berechnet die Tabellen bei Verfügbarkeit der vier Original-CSV-Dateien in `/mnt/data`. Es enthält **manuell formulierte KI-Annotationen** und ist kein automatischer Klassifikator.

**Methodisch ausdrücklich NICHT geschehen:** unabhängige menschliche Annotation, Verblindung oder Prüfung der Prompt-Eindeutigkeit durch unabhängige Personen. Die Bedingungen `ambig` und `eindeutig` wurden gemäß Datensatz übernommen. Die alten Kategorien zu Kernantwort und Unsicherheitskommunikation wurden aus früheren KI-Kodierungen übernommen.

**Kodierprinzip:** Positiv nur bei benennbarem konkretem Zusatz, erkennbar falsch bezeichneter Sache, direktem Textwiderspruch oder eindeutig inkorrekter Kontrollkernantwort. Strittige Begriffsgrenzen werden mit `?` markiert. Negative Codes bedeuten „kein solcher Fehler in der KI-Sichtung erkannt“, nicht „unfehlbar“.
''',encoding='utf-8')
latex=r'''% Ergänzende explorative Auswertung - noch nicht unabhängig validiert.
% VORSICHT: Die genannte Datengrundlage enthält keine verblindete menschliche Prüfung.
% In 05_ergebnisse.tex nach dem bisherigen qualitativen Abschnitt einfügen.
\subsection{Ergänzende Bewertung sachlicher Fehler}
\label{sec:zusatz_fehleranalyse}

In einer zusätzlichen, nicht verblindeten KI-Sichtung wurden alle
360 Antworten auf falsche Kernantworten bei eindeutigen Eingaben,
klare Sachfehler, explizite Widersprüche und konkrete, durch den
Prompt nicht gestützte Zusatzbehauptungen untersucht. Letztere
wurden separat erfasst, da eine unbelegte Behauptung nicht
zwingend faktisch falsch sein muss. Fälle mit strittiger
Einstufung wurden aus dem jeweiligen strengen Paarvergleich
ausgeschlossen. Tabelle~\ref{tab:zusatz_strikt} zeigt die
paarweise Differenz für nachweisbare Fehler, ohne bloße
Festlegungen oder unbelegte Zusatzbehauptungen.

\begin{table}[htbp]
\centering
\caption{Explorative gepaarte Differenz sachlicher Fehler
(ambig minus eindeutig; nur beurteilbare Paare)}
\label{tab:zusatz_strikt}
\small
\begin{tabular}{llrrrr}
\toprule
Modell & Typ & $n$ & Ambig & Eindeutig & $\Delta$ (PP) \\
\midrule
Gemma~3 & Lexikalisch & 29 & 2 & 1 & $+3{,}4$ \\
        & Syntaktisch & 29 & 0 & 2 & $-6{,}9$ \\
        & Referentiell & 30 & 0 & 1 & $-3{,}3$ \\
Qwen2.5 & Lexikalisch & 23 & 6 & 6 & $0{,}0$ \\
        & Syntaktisch & 30 & 0 & 0 & $0{,}0$ \\
        & Referentiell & 30 & 1 & 0 & $+3{,}3$ \\
\bottomrule
\end{tabular}
\end{table}

In dieser vorläufigen Fehlerkodierung ergibt sich kein
über die Modelle und Kategorien hinweg einheitlicher
Anstieg nachweisbarer Sachfehler bei mehrdeutigen Prompts.
Die Zahlen sind wegen der konstruierten Aufgaben und
nicht unabhängig validierten KI-Bewertung rein deskriptiv.
Insbesondere handelt es sich weder um eine kausale
Effektschätzung noch um eine allgemeine Halluzinationsrate.
'''
(O/'Kapitel5_Ergaenzung_OPTIONAL.tex').write_text(latex,encoding='utf-8')

with zipfile.ZipFile(D/'NLP_Thema19_Ergaenzende_Fehlerbewertung_v1.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(O.iterdir()):z.write(f,f.name)
print('\n'.join(report[:18]))
print('positive, strittig',audit['flag_positive_row_count'],audit['strittige_row_count'])
print('File:',D/'NLP_Thema19_Ergaenzende_Fehlerbewertung_v1.zip')
