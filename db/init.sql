CREATE DATABASE IF NOT EXISTS quizbot;
USE quizbot;

CREATE TABLE IF NOT EXISTS questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question_text VARCHAR(255) NOT NULL,
    option1 VARCHAR(100) NOT NULL,
    option2 VARCHAR(100) NOT NULL,
    option3 VARCHAR(100) NOT NULL,
    option4 VARCHAR(100) NOT NULL,
    correct_option INT NOT NULL CHECK (correct_option BETWEEN 1 AND 4)
);

INSERT INTO questions (question_text, option1, option2, option3, option4, correct_option) VALUES
('Ko nije bio sin Stefana Nemanje?', 'Rastko', 'Milutin', 'Vukan', 'Stefan', 2),
('Koja valuta se koristi u Irskoj?', 'Evro', 'Funta', 'Irska funta', 'Dandi', 1),
('Koja planeta je najbliza suncu?', 'Mars', 'Venera', 'Merkur', 'Neptun', 3),
('Ko je prva zena koja je osvojila Nobelovu nagradu?', 'Marija Kiri', 'Roza Parks', 'Marta Stjuart', 'Nijedna zena nije osvojila nagradu', 1),
('Koja zivotinja je prva klonirana?', 'Koza', 'Krava', 'Kokoska', 'Ovca', 4),
('Koji roman se zavrsava recenicom: Turci predjose ravnu?', 'Hajduk Stanko', 'Seobe', 'Deobe', 'Na Drini cuprija', 1),
('Od koga je Amerika otkupila Luizijanu?', 'Engleske', 'Italije', 'Spanije', 'Francuske', 4),
('Sta je najveca pustinja na svetu?', 'Sahara', 'Antarktik', 'Gobi', 'Kalahari', 2),
('Koji grad ima najvise stanovnika?', 'Njujork', 'Nju delhi', 'Tokio', 'Sao paulo', 3),
('Koja krvna grupa je univerzalni davalac krvi', 'Nulta pozitiv', 'AB pozitiv', 'Nulta negativ', 'AB negativ', 3),
('Koliko poena donosi touchdown u americkom fudbalu?', '6', '10', '8', '15', 1),
('Standardna viljuska ima koliko zubaca?', '4', '3', '5', '2', 1),
('Jednorog je nacionalna zivotinja koje drzave?', 'Skotske', 'Irske', 'Velsa', 'Severne Irske', 1),
('Koliko stranica ima heptagon', '5', '6', '7', '9', 3),
('Dzon Lenon je bio deo koje grupe?', 'U2', 'Guns n Roses', 'The beatles', 'Police', 3),
('Koja drzava nema zivotinju na svojoj zastavi?', 'Butan', 'Uganda', 'Dominika', 'Madagaskar', 4),
('Koji pevac je uspeo da havarise svoj auto cak 3 puta?', 'Sinan', 'Darko Lazic', 'Hari Mata Hari', 'Boban Rajovic', 2),
('Kako se zvao betmenov batler?', 'Alfred', 'Anton', 'Abolandar', 'Amarko', 1),
('Ko je glavni glumac u filmu Sesto culo?', 'Ben Aflek', 'Met Dejmon', 'Brus Vilis', 'Robert DeNiro', 3),
('Sta jede Grse u svojoj pesmi?', 'Pastu', 'Pizzu', 'Paprikas', 'Burger', 1),
('Koji reper je potopio splav svojim mega hitom Capcarap?', 'Cunami Flo', 'Devito', 'Nucci', 'Popov', 1),
('U kojoj saveznoj drzavi se nalazi Beograd?', 'Ilinois', 'Konektikat', 'Ajova', 'Nebraska', 4),
('Replika: Sladjana je najseljackije ime! Dolazi iz kog filma?', 'Lajanje na zvezde', 'Kad porastem bicu kengur', 'Klopka', 'Parada', 2),
('Koja drzava je osvojila prvo svetsko prvenstvo u fudbalu 1930. godine?', 'SAD', 'Italija', 'Urugvaj', 'Jugoslavija', 3),
('Kojom disciplinom se bavio Dzesi Ovens?', 'Skakanje u dalj', 'Skok u vis', 'Trcanje', 'Bacanje koplja', 3),
('Iz koje drzave dolazi slatkis Toblerone?', 'Belgija', 'Francuska', 'Luksemburg', 'Svajcarska', 4),
('Kako se zove glavni junak u pokemonima na japanskom?', 'Satoshi', 'Nakata', 'Shimizu', 'Keisuke', 1),
('Koja reka je najduza na svetu?', 'Jankcekjang', 'Volga', 'Nil', 'Ob', 3),
('Ko je napisao Frankenstajna', 'Danijela Stil', 'Agata Kristi', 'Meri Shelly', 'Kristina Dizi', 3),
('Gde se nalaze Petronas kule?', 'Kuala Lumpur', 'Pnom Pen', 'Ulan bator', 'Simit Saraj', 1),
('Izbaci uljeza:', 'Oksford', 'Kembridz', 'Yale', 'Durham', 3),
('Alma quattro je u Srbiji poznata po:', 'Toalet papiru', 'Trotinetima', 'Klimama', 'Bilbordima', 4),
('Koja se valuta koristi u Ujedinjenim Arapskim Emiratima?', 'Dinar', 'Dirham', 'Drahma', 'Dolar', 2),
('Ko je bio prvi covek na mesecu?', 'Luis Armstrong', 'Luis Kenedi', 'Nil Armstrong', 'Lens Armstrong', 3),
('Koja zemlja nije imala papu?', 'SAD', 'Italija', 'Argentina', 'Poljska', 1),
('Koji domaci glumac se kandidovao za predsednika drzave?', 'Marko Nikolic', 'Bata Zivojinovic', 'Milos Bikovic', 'Josif Tatic', 2),
('Uz hokej, sta je jos nacionalni sport Kanade?', 'Kosarka', 'Fudbal', 'Lakros', 'Kvidic', 3),
('Od koje drzave NISMO uzeli tramvaje?', 'Svajcarska', 'Turska', 'Ceska', 'Francuska', 4),
('Koji sisar leze jaja?', 'Kljunar', 'Hrcak', 'Morsko prase', 'Cincila', 1),
('Sa koliko meseci je Urosa ostavio otac?', '10', '14', '7', '20', 2);

CREATE TABLE IF NOT EXISTS scores (
    user_id VARCHAR(50) PRIMARY KEY,
    points INT DEFAULT 0
);
