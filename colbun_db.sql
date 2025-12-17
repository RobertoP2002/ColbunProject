-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 07-11-2025 a las 01:32:55
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.0.30

CREATE DATABASE IF NOT EXISTS `colbun_db`;
USE `colbun_db`;

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `colbun_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add contenido web', 7, 'add_contenidoweb'),
(26, 'Can change contenido web', 7, 'change_contenidoweb'),
(27, 'Can delete contenido web', 7, 'delete_contenidoweb'),
(28, 'Can view contenido web', 7, 'view_contenidoweb'),
(29, 'Can add usuario', 8, 'add_usuario'),
(30, 'Can change usuario', 8, 'change_usuario'),
(31, 'Can delete usuario', 8, 'delete_usuario'),
(32, 'Can view usuario', 8, 'view_usuario'),
(33, 'Can add reserva', 9, 'add_reserva'),
(34, 'Can change reserva', 9, 'change_reserva'),
(35, 'Can delete reserva', 9, 'delete_reserva'),
(36, 'Can view reserva', 9, 'view_reserva'),
(37, 'Can add notificacion email', 10, 'add_notificacionemail'),
(38, 'Can change notificacion email', 10, 'change_notificacionemail'),
(39, 'Can delete notificacion email', 10, 'delete_notificacionemail'),
(40, 'Can view notificacion email', 10, 'view_notificacionemail'),
(41, 'Can add multimedia', 11, 'add_multimedia'),
(42, 'Can change multimedia', 11, 'change_multimedia'),
(43, 'Can delete multimedia', 11, 'delete_multimedia'),
(44, 'Can view multimedia', 11, 'view_multimedia'),
(45, 'Can add estadistica', 12, 'add_estadistica'),
(46, 'Can change estadistica', 12, 'change_estadistica'),
(47, 'Can delete estadistica', 12, 'delete_estadistica'),
(48, 'Can view estadistica', 12, 'view_estadistica'),
(49, 'Can add calificacion', 13, 'add_calificacion'),
(50, 'Can change calificacion', 13, 'change_calificacion'),
(51, 'Can delete calificacion', 13, 'delete_calificacion'),
(52, 'Can view calificacion', 13, 'view_calificacion'),
(53, 'Can add visitante', 14, 'add_visitante'),
(54, 'Can change visitante', 14, 'change_visitante'),
(55, 'Can delete visitante', 14, 'delete_visitante'),
(56, 'Can view visitante', 14, 'view_visitante');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$1000000$I7RQtZqRaiPfVjH1nt7Sai$/aJQ7yLlZc0hKtIDAemRg2NQAtl1aBki4k18TGTQfZM=', '2025-11-07 00:31:17.000000', 1, 'admin', '', '', 'admin@admin.cl', 1, 1, '2025-11-07 00:31:05.000000');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `calificaciones`
--

CREATE TABLE `calificaciones` (
  `id_calificacion` int(11) NOT NULL,
  `puntuacion` int(11) NOT NULL,
  `comentario` longtext NOT NULL,
  `publicado` tinyint(1) NOT NULL,
  `fecha_calificacion` date NOT NULL,
  `id_reserva_id` int(11) NOT NULL,
  `id_usuario_calificador_id` int(11) NOT NULL,
  `id_usuario_moderador_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `contenido_web`
--

CREATE TABLE `contenido_web` (
  `id_contenido` int(11) NOT NULL,
  `tipo_pagina` varchar(20) NOT NULL,
  `titulo` varchar(200) NOT NULL,
  `cuerpo_texto` longtext NOT NULL,
  `estado` varchar(20) NOT NULL,
  `fecha_publicacion` datetime(6) DEFAULT NULL,
  `id_usuario_autor_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(13, 'colbunprojectApp', 'calificacion'),
(7, 'colbunprojectApp', 'contenidoweb'),
(12, 'colbunprojectApp', 'estadistica'),
(11, 'colbunprojectApp', 'multimedia'),
(10, 'colbunprojectApp', 'notificacionemail'),
(9, 'colbunprojectApp', 'reserva'),
(8, 'colbunprojectApp', 'usuario'),
(14, 'colbunprojectApp', 'visitante'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-11-07 00:28:56.000000'),
(2, 'auth', '0001_initial', '2025-11-07 00:28:57.000000'),
(3, 'admin', '0001_initial', '2025-11-07 00:28:57.000000'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-11-07 00:28:57.000000'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-11-07 00:28:57.000000'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-11-07 00:28:57.000000'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-11-07 00:28:57.000000'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-11-07 00:28:57.000000'),
(9, 'auth', '0004_alter_user_username_opts', '2025-11-07 00:28:57.000000'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-11-07 00:28:57.000000'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-11-07 00:28:57.000000'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-11-07 00:28:57.000000'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-11-07 00:28:57.000000'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-11-07 00:28:57.000000'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-11-07 00:28:57.000000'),
(16, 'auth', '0011_update_proxy_permissions', '2025-11-07 00:28:57.000000'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-11-07 00:28:57.000000'),
(18, 'colbunprojectApp', '0001_initial', '2025-11-07 00:28:57.000000'),
(19, 'sessions', '0001_initial', '2025-11-07 00:28:57.000000');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estadisticas`
--

CREATE TABLE `estadisticas` (
  `id_estadistica` int(11) NOT NULL,
  `fecha` date NOT NULL,
  `total_visitantes` int(11) NOT NULL,
  `visitantes_colegios` int(11) NOT NULL,
  `visitantes_turistas` int(11) NOT NULL,
  `reservas_aprobadas` int(11) NOT NULL,
  `visitas_web` int(11) NOT NULL,
  `id_usuario_actualizacion_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `multimedia`
--

CREATE TABLE `multimedia` (
  `id_multimedia` int(11) NOT NULL,
  `nombre_archivo` varchar(200) NOT NULL,
  `tipo` varchar(20) NOT NULL,
  `url_almacenamiento` varchar(100) DEFAULT NULL,
  `fecha_subida` datetime(6) NOT NULL,
  `id_contenido_id` int(11) NOT NULL,
  `id_usuario_subida_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `notificaciones_email`
--

CREATE TABLE `notificaciones_email` (
  `id_notificacion` int(11) NOT NULL,
  `tipo_notificacion` varchar(20) NOT NULL,
  `destinatario_email` varchar(254) NOT NULL,
  `asunto` varchar(200) NOT NULL,
  `estado_envio` varchar(20) NOT NULL,
  `fecha_envio` datetime(6) NOT NULL,
  `id_reserva_id` int(11) NOT NULL,
  `id_usuario_generador_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reservas`
--

CREATE TABLE `reservas` (
  `id_reserva` int(11) NOT NULL,
  `codigo_reserva` varchar(50) NOT NULL,
  `fecha_visita` date NOT NULL,
  `hora_inicio` time(6) NOT NULL,
  `numero_visitantes` int(11) NOT NULL,
  `tipo_grupo` varchar(20) NOT NULL,
  `nombre_institucion` varchar(100) NOT NULL,
  `observaciones` longtext DEFAULT NULL,
  `estado` varchar(20) NOT NULL,
  `motivo_rechazo` longtext DEFAULT NULL,
  `fecha_solicitud` date NOT NULL,
  `id_usuario_aprobador_id` int(11) DEFAULT NULL,
  `id_usuario_solicitante_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id_usuario` int(11) NOT NULL,
  `tipo_usuario` varchar(20) NOT NULL,
  `rol` varchar(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `email` varchar(254) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `telefono` varchar(15) DEFAULT NULL,
  `institucion` varchar(100) DEFAULT NULL,
  `requiere_login` tinyint(1) NOT NULL,
  `activo` tinyint(1) NOT NULL,
  `fecha_creacion` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `visitantes`
--

CREATE TABLE `visitantes` (
  `id_visitante` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `rut` varchar(12) NOT NULL,
  `edad` int(11) DEFAULT NULL,
  `tipo_visitante` varchar(20) NOT NULL,
  `id_reserva_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `calificaciones`
--
ALTER TABLE `calificaciones`
  ADD PRIMARY KEY (`id_calificacion`),
  ADD KEY `calificaciones_id_reserva_id_b9a6899d_fk_reservas_id_reserva` (`id_reserva_id`),
  ADD KEY `calificaciones_id_usuario_calificad_212bdab6_fk_usuarios_` (`id_usuario_calificador_id`),
  ADD KEY `calificaciones_id_usuario_moderador_68071f08_fk_usuarios_` (`id_usuario_moderador_id`);

--
-- Indices de la tabla `contenido_web`
--
ALTER TABLE `contenido_web`
  ADD PRIMARY KEY (`id_contenido`),
  ADD KEY `contenido_web_id_usuario_autor_id_6bfe0b68_fk_usuarios_` (`id_usuario_autor_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `estadisticas`
--
ALTER TABLE `estadisticas`
  ADD PRIMARY KEY (`id_estadistica`),
  ADD UNIQUE KEY `fecha` (`fecha`),
  ADD KEY `estadisticas_id_usuario_actualiza_8793cf17_fk_usuarios_` (`id_usuario_actualizacion_id`);

--
-- Indices de la tabla `multimedia`
--
ALTER TABLE `multimedia`
  ADD PRIMARY KEY (`id_multimedia`),
  ADD KEY `multimedia_id_contenido_id_0aff4c0e_fk_contenido` (`id_contenido_id`),
  ADD KEY `multimedia_id_usuario_subida_id_fb3526e9_fk_usuarios_id_usuario` (`id_usuario_subida_id`);

--
-- Indices de la tabla `notificaciones_email`
--
ALTER TABLE `notificaciones_email`
  ADD PRIMARY KEY (`id_notificacion`),
  ADD KEY `notificaciones_email_id_reserva_id_4a15ccb8_fk_reservas_` (`id_reserva_id`),
  ADD KEY `notificaciones_email_id_usuario_generador_c8ad1ea3_fk_usuarios_` (`id_usuario_generador_id`);

--
-- Indices de la tabla `reservas`
--
ALTER TABLE `reservas`
  ADD PRIMARY KEY (`id_reserva`),
  ADD UNIQUE KEY `codigo_reserva` (`codigo_reserva`),
  ADD KEY `reservas_id_usuario_aprobador_id_39b1c8b1_fk_usuarios_id_usuario` (`id_usuario_aprobador_id`),
  ADD KEY `reservas_id_usuario_solicitan_3b3aa8cd_fk_usuarios_` (`id_usuario_solicitante_id`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indices de la tabla `visitantes`
--
ALTER TABLE `visitantes`
  ADD PRIMARY KEY (`id_visitante`),
  ADD KEY `visitantes_id_reserva_id_2a1e99bd_fk_reservas_id_reserva` (`id_reserva_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `calificaciones`
--
ALTER TABLE `calificaciones`
  MODIFY `id_calificacion` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `contenido_web`
--
ALTER TABLE `contenido_web`
  MODIFY `id_contenido` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT de la tabla `estadisticas`
--
ALTER TABLE `estadisticas`
  MODIFY `id_estadistica` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `multimedia`
--
ALTER TABLE `multimedia`
  MODIFY `id_multimedia` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `notificaciones_email`
--
ALTER TABLE `notificaciones_email`
  MODIFY `id_notificacion` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `reservas`
--
ALTER TABLE `reservas`
  MODIFY `id_reserva` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `visitantes`
--
ALTER TABLE `visitantes`
  MODIFY `id_visitante` int(11) NOT NULL AUTO_INCREMENT;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `calificaciones`
--
ALTER TABLE `calificaciones`
  ADD CONSTRAINT `calificaciones_id_reserva_id_b9a6899d_fk_reservas_id_reserva` FOREIGN KEY (`id_reserva_id`) REFERENCES `reservas` (`id_reserva`),
  ADD CONSTRAINT `calificaciones_id_usuario_calificad_212bdab6_fk_usuarios_` FOREIGN KEY (`id_usuario_calificador_id`) REFERENCES `usuarios` (`id_usuario`),
  ADD CONSTRAINT `calificaciones_id_usuario_moderador_68071f08_fk_usuarios_` FOREIGN KEY (`id_usuario_moderador_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `contenido_web`
--
ALTER TABLE `contenido_web`
  ADD CONSTRAINT `contenido_web_id_usuario_autor_id_6bfe0b68_fk_usuarios_` FOREIGN KEY (`id_usuario_autor_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `estadisticas`
--
ALTER TABLE `estadisticas`
  ADD CONSTRAINT `estadisticas_id_usuario_actualiza_8793cf17_fk_usuarios_` FOREIGN KEY (`id_usuario_actualizacion_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `multimedia`
--
ALTER TABLE `multimedia`
  ADD CONSTRAINT `multimedia_id_contenido_id_0aff4c0e_fk_contenido` FOREIGN KEY (`id_contenido_id`) REFERENCES `contenido_web` (`id_contenido`),
  ADD CONSTRAINT `multimedia_id_usuario_subida_id_fb3526e9_fk_usuarios_id_usuario` FOREIGN KEY (`id_usuario_subida_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `notificaciones_email`
--
ALTER TABLE `notificaciones_email`
  ADD CONSTRAINT `notificaciones_email_id_reserva_id_4a15ccb8_fk_reservas_` FOREIGN KEY (`id_reserva_id`) REFERENCES `reservas` (`id_reserva`),
  ADD CONSTRAINT `notificaciones_email_id_usuario_generador_c8ad1ea3_fk_usuarios_` FOREIGN KEY (`id_usuario_generador_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `reservas`
--
ALTER TABLE `reservas`
  ADD CONSTRAINT `reservas_id_usuario_aprobador_id_39b1c8b1_fk_usuarios_id_usuario` FOREIGN KEY (`id_usuario_aprobador_id`) REFERENCES `usuarios` (`id_usuario`),
  ADD CONSTRAINT `reservas_id_usuario_solicitan_3b3aa8cd_fk_usuarios_` FOREIGN KEY (`id_usuario_solicitante_id`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `visitantes`
--
ALTER TABLE `visitantes`
  ADD CONSTRAINT `visitantes_id_reserva_id_2a1e99bd_fk_reservas_id_reserva` FOREIGN KEY (`id_reserva_id`) REFERENCES `reservas` (`id_reserva`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
