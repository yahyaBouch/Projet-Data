--
-- PostgreSQL database dump
--

\restrict 7WqRSHF9PVnTkleetP2h51TqEnbobALje2FaGqHIoJNcGe5SxJQ2yHij45rEl65

-- Dumped from database version 16.16 (Debian 16.16-1.pgdg13+1)
-- Dumped by pg_dump version 16.16 (Debian 16.16-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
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
-- Name: dim_meteo; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_meteo (
    heure_utc timestamp with time zone NOT NULL,
    temperature_2m double precision,
    precipitation double precision,
    wind_speed_10m double precision
);


--
-- Name: dim_station; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_station (
    station_id bigint NOT NULL,
    name text NOT NULL,
    lat double precision,
    lon double precision,
    capacity integer
);


--
-- Name: fait_releve; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.fait_releve (
    station_id bigint NOT NULL,
    horodatage_utc timestamp with time zone NOT NULL,
    heure_utc timestamp with time zone,
    num_bikes_available integer,
    num_docks_available integer,
    velos_mecaniques integer,
    velos_electriques integer
);


--
-- Name: dim_meteo dim_meteo_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_meteo
    ADD CONSTRAINT dim_meteo_pkey PRIMARY KEY (heure_utc);


--
-- Name: dim_station dim_station_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_station
    ADD CONSTRAINT dim_station_pkey PRIMARY KEY (station_id);


--
-- Name: fait_releve fait_releve_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fait_releve
    ADD CONSTRAINT fait_releve_pkey PRIMARY KEY (station_id, horodatage_utc);


--
-- Name: fait_releve fait_releve_heure_utc_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fait_releve
    ADD CONSTRAINT fait_releve_heure_utc_fkey FOREIGN KEY (heure_utc) REFERENCES public.dim_meteo(heure_utc);


--
-- Name: fait_releve fait_releve_station_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fait_releve
    ADD CONSTRAINT fait_releve_station_id_fkey FOREIGN KEY (station_id) REFERENCES public.dim_station(station_id);


--
-- PostgreSQL database dump complete
--

\unrestrict 7WqRSHF9PVnTkleetP2h51TqEnbobALje2FaGqHIoJNcGe5SxJQ2yHij45rEl65

