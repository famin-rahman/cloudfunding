/*
SQLyog Community v13.1.5  (64 bit)
MySQL - 5.6.12-log : Database - crowdfunding
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`crowdfunding` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `crowdfunding`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=latin1;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add login',7,'add_login'),
(26,'Can change login',7,'change_login'),
(27,'Can delete login',7,'delete_login'),
(28,'Can view login',7,'view_login'),
(29,'Can add user',8,'add_user'),
(30,'Can change user',8,'change_user'),
(31,'Can delete user',8,'delete_user'),
(32,'Can view user',8,'view_user'),
(33,'Can add organization',9,'add_organization'),
(34,'Can change organization',9,'change_organization'),
(35,'Can delete organization',9,'delete_organization'),
(36,'Can view organization',9,'view_organization'),
(37,'Can add complaint',10,'add_complaint'),
(38,'Can change complaint',10,'change_complaint'),
(39,'Can delete complaint',10,'delete_complaint'),
(40,'Can view complaint',10,'view_complaint'),
(41,'Can add charity_request',11,'add_charity_request'),
(42,'Can change charity_request',11,'change_charity_request'),
(43,'Can delete charity_request',11,'delete_charity_request'),
(44,'Can view charity_request',11,'view_charity_request'),
(45,'Can add reqstatus',12,'add_reqstatus'),
(46,'Can change reqstatus',12,'change_reqstatus'),
(47,'Can delete reqstatus',12,'delete_reqstatus'),
(48,'Can view reqstatus',12,'view_reqstatus');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=latin1;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(11,'Myapp','charity_request'),
(10,'Myapp','complaint'),
(7,'Myapp','login'),
(9,'Myapp','organization'),
(12,'Myapp','reqstatus'),
(8,'Myapp','user'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'Myapp','0001_initial','2023-08-20 07:49:59.802776'),
(2,'contenttypes','0001_initial','2023-08-20 07:49:59.923330'),
(3,'auth','0001_initial','2023-08-20 07:50:01.598868'),
(4,'admin','0001_initial','2023-08-20 07:50:02.004365'),
(5,'admin','0002_logentry_remove_auto_add','2023-08-20 07:50:02.020116'),
(6,'admin','0003_logentry_add_action_flag_choices','2023-08-20 07:50:02.052081'),
(7,'contenttypes','0002_remove_content_type_name','2023-08-20 07:50:02.291336'),
(8,'auth','0002_alter_permission_name_max_length','2023-08-20 07:50:02.420524'),
(9,'auth','0003_alter_user_email_max_length','2023-08-20 07:50:02.547531'),
(10,'auth','0004_alter_user_username_opts','2023-08-20 07:50:02.574700'),
(11,'auth','0005_alter_user_last_login_null','2023-08-20 07:50:02.685135'),
(12,'auth','0006_require_contenttypes_0002','2023-08-20 07:50:02.702745'),
(13,'auth','0007_alter_validators_add_error_messages','2023-08-20 07:50:02.716766'),
(14,'auth','0008_alter_user_username_max_length','2023-08-20 07:50:02.849136'),
(15,'auth','0009_alter_user_last_name_max_length','2023-08-20 07:50:02.981735'),
(16,'auth','0010_alter_group_name_max_length','2023-08-20 07:50:03.111150'),
(17,'auth','0011_update_proxy_permissions','2023-08-20 07:50:03.142401'),
(18,'auth','0012_alter_user_first_name_max_length','2023-08-20 07:50:03.268505'),
(19,'sessions','0001_initial','2023-08-20 07:50:03.413694'),
(20,'Myapp','0002_alter_complaint_date','2023-10-01 05:28:59.019832'),
(21,'Myapp','0003_charity_request','2023-10-08 05:06:34.221266'),
(22,'Myapp','0002_auto_20240112_2053','2024-01-13 04:53:21.191757');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('9bvtdg0msq5ees2jkxfk8gbxitwihf2j','NjJmN2U3ZTYwZWNhNzJiOGUyM2U3NTU3OTAyOGZhNjg2NDM1ZjVmNDp7ImxpZCI6MTh9','2024-02-15 06:03:00.562163'),
('cox75l63lypz7fysu26fr3pprkohz1gw','eyJsaWQiOjF9:1qfM4r:XOV6gxRIoN-XP64rLY35gJG-fqSd4F4FkHDQRocr0B8','2023-09-24 15:10:21.551493'),
('d8fvorq3qyvridw1popp6vq2e3e1yebr','eyJsaWQiOjExfQ:1r6ZNf:U0W4a5SXQUzN_73YSdEqxrOibeLvPmbJpwuib16-mgg','2023-12-08 16:50:15.060500'),
('nahca67fpw05aujxtmosnwye6151ojqc','eyJsaWQiOjExfQ:1qwbdB:Y9FDbSDCRQ1nr7NvPyQ_roGYIgE1-FSajJ7o4HPkTiY','2023-11-11 05:13:05.213549');

/*Table structure for table `myapp_charity_request` */

DROP TABLE IF EXISTS `myapp_charity_request`;

CREATE TABLE `myapp_charity_request` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `donation_amount` double NOT NULL,
  `request_date` date NOT NULL,
  `donation_motive` varchar(200) NOT NULL,
  `discription` varchar(200) NOT NULL,
  `document1` varchar(100) NOT NULL,
  `status` varchar(50) NOT NULL,
  `ORGANIZATION_id` bigint(20) NOT NULL,
  `document2` varchar(100) NOT NULL,
  `document3` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `Myapp_charity_reques_ORGANIZATION_id_381c32b7_fk_Myapp_org` (`ORGANIZATION_id`),
  CONSTRAINT `Myapp_charity_reques_ORGANIZATION_id_381c32b7_fk_Myapp_org` FOREIGN KEY (`ORGANIZATION_id`) REFERENCES `myapp_organization` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_charity_request` */

insert  into `myapp_charity_request`(`id`,`date`,`donation_amount`,`request_date`,`donation_motive`,`discription`,`document1`,`status`,`ORGANIZATION_id`,`document2`,`document3`) values 
(14,'2023-10-13',1000000,'2023-10-13','school','for education purpose','/media/20231013-213816.jpg','reject',16,'1','1'),
(15,'2023-10-13',300000,'2023-10-13','hospital','for medical expense','/media/20231013-222543.jpg','approve',16,'1','1');

/*Table structure for table `myapp_complaint` */

DROP TABLE IF EXISTS `myapp_complaint`;

CREATE TABLE `myapp_complaint` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `status` varchar(200) NOT NULL,
  `complaint` varchar(200) NOT NULL,
  `reply` varchar(200) NOT NULL,
  `USER_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `Myapp_complaint_USER_id_b438ba00_fk_Myapp_user_id` (`USER_id`),
  CONSTRAINT `Myapp_complaint_USER_id_b438ba00_fk_Myapp_user_id` FOREIGN KEY (`USER_id`) REFERENCES `myapp_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_complaint` */

insert  into `myapp_complaint`(`id`,`date`,`status`,`complaint`,`reply`,`USER_id`) values 
(10,'2023-09-30','replied','jkshjk','we will check it immediatly',5),
(11,'2023-09-30','replied','abcdefghijklmn','opqrst2uvwxyzder',5),
(12,'2023-10-07','pending','ss','pending',5),
(13,'2023-10-27','pending','hfhjhf','pending',4),
(14,'2023-11-24','pending','abcdefg','pending',4),
(15,'2023-12-29','replied','there is a issue','checked..',6),
(16,'2023-12-31','pending','i can\'t view oraganization donation requests','pending',6),
(17,'2024-01-12','pending','asdasd','pending',7);

/*Table structure for table `myapp_login` */

DROP TABLE IF EXISTS `myapp_login`;

CREATE TABLE `myapp_login` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `username` varchar(100) NOT NULL,
  `password` varchar(20) NOT NULL,
  `type` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_login` */

insert  into `myapp_login`(`id`,`username`,`password`,`type`) values 
(1,'admin@gmail.com','admin','admin'),
(8,'cat@gmail.com','catworld','organization'),
(10,'ayisha@gmail.com','111','user'),
(11,'pachu@gmail.com','af','user'),
(15,'fidavellengara@gmail.com','fida1234','user'),
(16,'blackpink@gmail.com','blackpink','organization'),
(17,'harkhijar@gmail.com','harkhijar','organization'),
(18,'organization@gmail.com','organization','organization'),
(19,'user@gmail.com','','user'),
(20,'user@gmail.com','user','user'),
(21,'organization@gmail.com','112','user'),
(22,'blackpink@gmail.com','11','pending');

/*Table structure for table `myapp_organization` */

DROP TABLE IF EXISTS `myapp_organization`;

CREATE TABLE `myapp_organization` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `logo` varchar(100) NOT NULL,
  `organizationname` varchar(50) NOT NULL,
  `buildingno` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone` int(11) NOT NULL,
  `place` varchar(50) NOT NULL,
  `district` varchar(50) NOT NULL,
  `state` varchar(50) NOT NULL,
  `pincode` int(11) NOT NULL,
  `status` varchar(50) NOT NULL,
  `LOGIN_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `Myapp_organization_LOGIN_id_a777c478_fk_Myapp_login_id` (`LOGIN_id`),
  CONSTRAINT `Myapp_organization_LOGIN_id_a777c478_fk_Myapp_login_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_organization` */

insert  into `myapp_organization`(`id`,`logo`,`organizationname`,`buildingno`,`email`,`phone`,`place`,`district`,`state`,`pincode`,`status`,`LOGIN_id`) values 
(16,'/media/20230831-215309.jpg','cat','43','cat@gmail.com',98763654,'catcity','cattown','catworld12',34567890,'approve',8),
(17,'/media/20231231-051647.jpg','black pink','1001','blackpink@gmail.com',222222222,'kochi','eranankulam','kerala',32123,'reject',16),
(18,'/media/20231231-053151.jpg','hark hijar','112','harkhijar@gmail.com',3333333,'calicut','kozhikode','kerala',6453,'approve',17),
(19,'/media/20240105-202608.jpg','organization','47','organization@gmail.com',1234567890,'Parappanangadi','malappuram','kerala',676303,'approve',18),
(20,'/media/20240112-203520.jpg','black pink','122','blackpink@gmail.com',222222222,'Parappanangadi','eranankulam','kerala',32123,'pending',22);

/*Table structure for table `myapp_reqstatus` */

DROP TABLE IF EXISTS `myapp_reqstatus`;

CREATE TABLE `myapp_reqstatus` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `policyid` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_reqstatus` */

insert  into `myapp_reqstatus`(`id`,`policyid`,`status`) values 
(17,'4','approved'),
(18,'3','approved'),
(19,'5','rejected'),
(20,'7','approved'),
(21,'1','approved'),
(22,'2','approved'),
(23,'6','approved');

/*Table structure for table `myapp_user` */

DROP TABLE IF EXISTS `myapp_user`;

CREATE TABLE `myapp_user` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `photo` varchar(50) NOT NULL,
  `name` varchar(50) NOT NULL,
  `dob` varchar(50) NOT NULL,
  `gender` varchar(10) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone` int(11) NOT NULL,
  `housename` varchar(50) NOT NULL,
  `place` varchar(50) NOT NULL,
  `district` varchar(50) NOT NULL,
  `state` varchar(50) NOT NULL,
  `pincode` int(11) NOT NULL,
  `LOGIN_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `Myapp_user_LOGIN_id_8f8d8327_fk_Myapp_login_id` (`LOGIN_id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `myapp_user` */

insert  into `myapp_user`(`id`,`photo`,`name`,`dob`,`gender`,`email`,`phone`,`housename`,`place`,`district`,`state`,`pincode`,`LOGIN_id`) values 
(4,'','afnapainatt','12-03-2003','Female','pachu@gmail.com',234567,'fathima manzil','Parappanangadi','malappuram','kerala',676303,11),
(5,'/media/20230930-201243.jpg','fida','12-03-2003','Female','ayisha@gmail.com',2147483647,'fathima manzil','Parappanangadi','malappuram','kerala',676319,13),
(6,'/media/20231229-201612.jpg','Fida mujeeb','24-04-2004','Female','fidavellengara@gmail.com',1237483600,'vellengara(h)','Parappanangadi','malappuram','kerala',676319,15),
(7,'/media/20240105-203541.jpg','user','06-01-2003','Male','user@gmail.com',2147483647,'user home','pgdi','malappuram','kerala',666666,20),
(8,'/media/20240112-200803.jpg','afna','2024-01-12','','organization@gmail.com',1234567890,'fgh','Parappanangadi','malappuram','kerala',676303,21);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
