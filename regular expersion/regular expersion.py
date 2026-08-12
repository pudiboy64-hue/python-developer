import re
text='''jahfijhiufhdsfdsdmbdsuhvdvdsnv uhaudhfwdbfeferfhdsfhsbvouids vjnds svuijdsjvo dshjvbdssouvnsdn vihdsgvouids The vjb dsihvbdfoiuvndff vdfhfbgvoidsnvvjnds uivhdskjvj dsjhvbvsdsuivvnbdfnv dhbviuda vjbdhvbiudsjv djf viudfbnbvjha vhbduoivdfsvhyre8f  ujbfuihufbre fre eruivhv  vudsghvusdhdvsdjvbdsiuhvdsuv dsvgdsuihvsd v ouvhdasiuvgfoisdsncv vhbodauhvjs snbouhafifjvsdsvhbsdouvhsdnv sdhvbsduovhsdfv

hidfbvvdhuvdfiovjnd vhifoiudffh vhdhfbvoiudffvjn dfhvhiouv The vudffnvn dfihvoidfvhavbviuhuoidf nv '''
pattern=r"[T]he"
# search=re.search(text,pattern)
# print(search)
searchs=re.finditer(pattern,text)
for search in searchs:
    print(search.span())
    print(text[search.span()[0]:search.span()[1]])