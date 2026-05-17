--
-- PostgreSQL database dump
--

\restrict 58AGrlxkZ3qgbIYmQiep65aZLq4v2984NVSGEGNznVt04N2h4oMAVWJOpDpn9tq

-- Dumped from database version 17.7 (Ubuntu 17.7-3.pgdg24.04+1)
-- Dumped by pg_dump version 17.7 (Ubuntu 17.7-3.pgdg24.04+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: nutdes; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.nutdes (
    "Nutrient code" integer NOT NULL,
    "Nutrient description" text NOT NULL,
    "Nutrient description abbrev" text,
    "Nutrient unit" text,
    "Date added" text,
    "Last modified" text
);


ALTER TABLE public.nutdes OWNER TO postgres;

--
-- Data for Name: nutdes; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.nutdes ("Nutrient code", "Nutrient description", "Nutrient description abbrev", "Nutrient unit", "Date added", "Last modified") FROM stdin;
203	Protein	Pro	g	10/29/1997	10/29/1997
204	Total Fat	Fat	g	10/29/1997	10/29/1997
205	Carbohydrate	Carb	g	10/29/1997	10/29/1997
207	Ash	Ash	g	10/29/1997	10/29/1997
208	Food Energy	FE	kcal	10/29/1997	10/29/1997
255	Moisture	Mois	g	10/29/1997	10/29/1997
269	Total Sugars	Sug	g	12/17/2013	12/17/2013
291	Total Dietary Fiber	TDF	g	10/29/1997	10/29/1997
301	Calcium	Ca	mg	10/29/1997	10/29/1997
303	Iron	Fe	mg	10/29/1997	10/29/1997
306	Potassium	K	mg	05/02/2017	05/02/2017
307	Sodium	Na	mg	10/29/1997	10/29/1997
320	Vitamin A, RAE	VitA, RAE	mcg	10/24/2024	10/24/2024
328	Vitamin D (D2 + D3)	VitD	mcg	05/02/2017	05/02/2017
401	Vitamin C	VitC	mg	10/29/1997	10/29/1997
539	Added Sugars	SugA	g	04/01/2022	04/01/2022
601	Cholesterol	Chol	mg	10/29/1997	10/29/1997
605	Total Trans	Trans	g	11/24/2005	11/24/2005
606	Saturated Fat	Sfat	g	10/29/1997	10/29/1997
\.


--
-- Name: nutdes nutdes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.nutdes
    ADD CONSTRAINT nutdes_pkey PRIMARY KEY ("Nutrient code");


--
-- PostgreSQL database dump complete
--

\unrestrict 58AGrlxkZ3qgbIYmQiep65aZLq4v2984NVSGEGNznVt04N2h4oMAVWJOpDpn9tq

