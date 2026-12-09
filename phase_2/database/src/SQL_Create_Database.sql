CREATE TABLE linhas (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
	linha VARCHAR (100) NOT NULL UNIQUE
);



CREATE TABLE locais (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
	local VARCHAR (100) NOT NULL UNIQUE,
	
	linha_id UUID NOT NULL,
	CONSTRAINT fk_linha_id
		FOREIGN KEY (linha_id)
		REFERENCES linhas (id)
);



CREATE TABLE edificios (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid (),
	edificio VARCHAR (100) NOT NULL UNIQUE,
	
	local_id UUID NOT NULL,
	CONSTRAINT fk_local_id
		FOREIGN KEY (local_id)
		REFERENCES locais (id)
);



CREATE TABLE salas (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid (),
	sala VARCHAR (100) NOT NULL UNIQUE,
	
	edificio_id UUID NOT NULL,
	CONSTRAINT fk_edificio_id
		FOREIGN KEY (edificio_id)
		REFERENCES edificios (id)
);



CREATE TABLE quadros (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid (),
	quadro VARCHAR (100) NOT NULL UNIQUE,
	origem_energia VARCHAR (100) NOT NULL,
	tipo_energia VARCHAR (50) NOT NULL,
	local_install VARCHAR (50) NOT NULL,
	
	sala_id UUID NOT NULL,
	CONSTRAINT fk_sala_id
		FOREIGN KEY (sala_id)
		REFERENCES salas (id)
);



CREATE TYPE estado_dispositivo_enum AS ENUM (
    'Ligado',
    'Desligado'
);
CREATE TABLE dispositivos (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid (),
	dispositivo VARCHAR (100) NOT NULL UNIQUE,
	fila_dispositivo INT NOT NULL,
	pos_dispositivo INT NOT NULL,
	estado_dispositivo estado_dispositivo_enum NOT NULL DEFAULT 'Ligado',
	tipo_dispositivo VARCHAR (50) NOT NULL,
	marca_dispositivo VARCHAR (50) NOT NULL,
	modelo VARCHAR (100) NOT NULL,
	corrente_nominal INT NOT NULL,
	cliente VARCHAR (50) NOT NULL,
	consumo_contratado INT NOT NULL,
	
	quadro_id UUID NOT NULL,
	CONSTRAINT fk_quadros_id
		FOREIGN KEY (quadro_id)
		REFERENCES quadros (id)
);



CREATE TABLE medicoes (
	ID UUID PRIMARY KEY DEFAULT gen_random_uuid (),
	voltagem INT NOT NULL,
	corrente INT NOT NULL,
	data TIMESTAMPTZ NOT NULL DEFAULT NOW (),
	
	dispositivo_id UUID NOT NULL,
	CONSTRAINT fk_dispositivo_id
		FOREIGN KEY (dispositivo_id)
		REFERENCES dispositivos (id)
);




