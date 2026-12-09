/*
INSERT INTO linhas (linha)
VALUES
	('Linha do Sul'),
	('Linha do Norte'),
	('Linha do Alentejo'),
	('Linha do Algarve'),
	('Linha do Sado');

SELECT * FROM linhas
"45cbbe0f-d31e-4022-981f-dd65a51b2089"	"Linha do Sul"
"2a831a6c-2df4-433a-8550-76726d038eca"	"Linha do Norte"
"f2f1755b-266a-4b7f-99b3-840811e4936c"	"Linha do Alentejo"
"fb9d4064-a169-4fd8-97e8-6f8802a52a6c"	"Linha do Algarve"
"87bba464-6d52-4170-839a-8a4095fa8a50"	"Linha do Sado"
*/

/*
INSERT INTO locais (local, linha_id)
VALUES
	('Agualva-Cacém', '45cbbe0f-d31e-4022-981f-dd65a51b2089'),
	('Porto', '2a831a6c-2df4-433a-8550-76726d038eca'),
	('Setúbal', 'f2f1755b-266a-4b7f-99b3-840811e4936c'),
	('Montemor', 'fb9d4064-a169-4fd8-97e8-6f8802a52a6c');

SELECT * FROM locais
"888e5794-d8e6-489d-8270-e4d0208e476f"	"Agualva-Cacém"
"27787f24-11af-4972-92e1-a3e45425ee77"	"Porto"
"0f61f47e-9071-4899-8d4b-182c39cd1df9"	"Setúbal"
"d06a897d-bf91-451c-93e5-472bf038fcea"	"Montemor"
*/

/*
INSERT INTO edificios (edificio, local_id)
VALUES 
	('Edificio A', '888e5794-d8e6-489d-8270-e4d0208e476f'),
	('Edificio D', '27787f24-11af-4972-92e1-a3e45425ee77'),
	('Edificio G', '0f61f47e-9071-4899-8d4b-182c39cd1df9'),
	('Edifico H', 'd06a897d-bf91-451c-93e5-472bf038fcea');

SELECT * FROM edificios
"2de4a481-765b-4eab-ae38-98b508c91706"	"Edificio A"
"80f09dcf-fe5e-4b6b-aeb5-362efad0df30"	"Edificio D"
"0388b84e-0c94-42fd-9698-cc308c0b698d"	"Edificio G"
"c0299925-9260-46e5-8528-b18676d4b69c"	"Edifico H"
*/

/*
INSERT INTO salas (sala, edificio_id)
VALUES 
	('Sala de Energia', '2de4a481-765b-4eab-ae38-98b508c91706'),
	('Sala de Energia B', '80f09dcf-fe5e-4b6b-aeb5-362efad0df30'),
	('Sala de Energia C', '0388b84e-0c94-42fd-9698-cc308c0b698d'),
	('Sala de Energia Z', 'c0299925-9260-46e5-8528-b18676d4b69c');

SELECT * FROM salas
"9055a0d9-0d5f-41d8-9b04-c85008e0dcb9"	"Sala de Energia"
"0248733b-385a-47b9-87d8-c4acc921d093"	"Sala de Energia B"
"e6cb3acc-c4a6-4018-b80e-e530dec9ab34"	"Sala de Energia C"
"24866065-00be-466b-8b5d-21c4e70aabfb"	"Sala de Energia Z"
*/

/*
INSERT INTO quadros (quadro, origem_energia, tipo_energia, local_install, sala_id)
VALUES
	('Quadro de Energia F', 'Empresa 1', 'AC', 'Parede', '9055a0d9-0d5f-41d8-9b04-c85008e0dcb9'),
	('Quadro de Energia D', 'Empresa 2', 'DC', 'Chão', '0248733b-385a-47b9-87d8-c4acc921d093'),
	('Quadro de Energia Z', 'Empresa 6', 'DC', 'Teto', 'e6cb3acc-c4a6-4018-b80e-e530dec9ab34'),
	('Quadro de Energia T', 'Empresa 43', 'AC', 'Parede', '24866065-00be-466b-8b5d-21c4e70aabfb');
	

SELECT * FROM quadros
"f5436f64-47ea-4d2b-a9d1-26b34799709e"	"Quadro de Energia F"	"Empresa 1"	"AC"	"Parede"
"bf70a7dd-67b4-4f0e-b982-91a7c0aa1cc6"	"Quadro de Energia D"	"Empresa 2"	"DC"	"Chão"
"8763d6a0-f59a-4f97-a3c8-7205ab672844"	"Quadro de Energia Z"	"Empresa 6"	"DC"	"Teto"
"78e8faa3-917b-4697-a896-119dd78483ea"	"Quadro de Energia T"	"Empresa 43"	"AC"	"Parede"
*/

/*
INSERT INTO dispositivos (dispositivo, fila_dispositivo, pos_dispositivo, estado_dispositivo, tipo_dispositivo, marca_dispositivo, modelo, corrente_nominal, cliente, consumo_contratado, quadro_id)
VALUES
	('ETR 32', 4, 5, 'Ligado', 'Disjuntor', 'Siemens', '320349', 10, 'IP', 30, 'f5436f64-47ea-4d2b-a9d1-26b34799709e'),
	('TEW 154', 3, 2, 'Ligado', 'Disjuntor', 'Siemens', '320349', 10, 'NOS', 30, 'f5436f64-47ea-4d2b-a9d1-26b34799709e'),
	('BCVD 32', 8, 1, 'Ligado', 'Bobina', 'Full', '88676', 20, 'VODAFONE', 60, 'f5436f64-47ea-4d2b-a9d1-26b34799709e');
SELECT * FROM dispositivos

"917e284b-5e8f-4abb-af99-004e9bee93ba"	"ETR 32"	4	5	"Ligado"	"Disjuntor"	"Siemens"	"320349"	10	"IP" 30
"2ad90f61-fef7-4d30-b1b0-62c6925b4ced"	"TEW 154"	3	2	"Ligado"	"Disjuntor"	"Siemens"	"320349"	10	"NOS" 30
"cd7788ab-d04b-4787-9f0d-9d978046aa42"	"BCVD 32"	8	1	"Ligado"	"Bobina"	"Full"	"88676"	20	"VODAFONE" 60








