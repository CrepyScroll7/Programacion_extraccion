CREATE DATABASE DesigualdadesEconoMX;
GO
USE DesigualdadesEconoMX;
Go

CREATE TABLE regiones(
	id_geografico VARCHAR(2) NOT NULL PRIMARY KEY,
	nombre_region Varchar(100) NOT NULL
);
GO

CREATE TABLE indicadores(
	id_indicador VARCHAR(20) NOT NULL PRIMARY KEY,
	nombre_indicador VARCHAR(150) NOT NULL
);
GO

CREATE TABLE valores(
	id_geografico VARCHAR(2) NOT NULL,
	id_indicador VARCHAR(20) NOT NULL,
	fecha INT NOT NULL,
	valor FLOAT NULL,

	PRIMARY KEY (id_geografico, id_indicador, fecha),
	FOREIGN KEY (id_geografico) REFERENCES regiones(id_geografico),
	FOREIGN KEY (id_indicador) REFERENCES indicadores(id_indicador)
);
GO