-- phpMyAdmin SQL Dump
-- version 4.1.12
-- http://www.phpmyadmin.net
--
-- Host: 127.0.0.1
-- Generation Time: Sep 20, 2024 at 06:23 AM
-- Server version: 5.6.16
-- PHP Version: 5.5.11

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `projectdb`
--

-- --------------------------------------------------------

--
-- Table structure for table `addagency`
--

CREATE TABLE IF NOT EXISTS `addagency` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `contact` int(11) NOT NULL,
  `email` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `photo` varchar(50) NOT NULL,
  `status` int(11) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=6 ;

--
-- Dumping data for table `addagency`
--

INSERT INTO `addagency` (`id`, `name`, `contact`, `email`, `password`, `photo`, `status`) VALUES
(1, 'American Airlines', 2147483647, 'aa@gmail.com', 'aa@123', 'american.jpg', 1),
(2, 'Emirates', 2147483647, 'emirates@gmail.com', 'em@123', 'Emirates.jpg', 1),
(3, 'Indian', 2147483647, 'indian@gmail.com', 'in@123', 'indian.jpg', 1),
(5, 'Delta', 2147483647, 'delta@gmail.com', 'delta', 'g3.jpg', 1);

-- --------------------------------------------------------

--
-- Table structure for table `addcategory`
--

CREATE TABLE IF NOT EXISTS `addcategory` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `category` varchar(30) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=7 ;

--
-- Dumping data for table `addcategory`
--

INSERT INTO `addcategory` (`id`, `category`) VALUES
(1, 'Flight time'),
(2, 'Staffs'),
(3, 'Food and Snacks');

-- --------------------------------------------------------

--
-- Table structure for table `addcrew`
--

CREATE TABLE IF NOT EXISTS `addcrew` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `pilot` varchar(20) NOT NULL,
  `copilot` varchar(20) NOT NULL,
  `air_hosters` varchar(20) NOT NULL,
  `flight_id` int(10) NOT NULL,
  `agency_id` int(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `addcrew`
--

INSERT INTO `addcrew` (`id`, `pilot`, `copilot`, `air_hosters`, `flight_id`, `agency_id`) VALUES
(1, 'John', 'Samuel', 'Sherin', 3, 2);

-- --------------------------------------------------------

--
-- Table structure for table `addflight`
--

CREATE TABLE IF NOT EXISTS `addflight` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `flight_name` varchar(30) NOT NULL,
  `flight_id` varchar(10) NOT NULL,
  `capacity` int(20) NOT NULL,
  `photo` varchar(100) NOT NULL,
  `agency_id` int(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=8 ;

--
-- Dumping data for table `addflight`
--

INSERT INTO `addflight` (`id`, `flight_name`, `flight_id`, `capacity`, `photo`, `agency_id`) VALUES
(3, 'EK201', 'E101', 498, 'EK201.jpg', 2),
(4, 'EK405', 'E102', 360, 'ek405.jpg', 2),
(5, 'AI101', 'IA101', 342, 'ai1.jpg', 3),
(6, '6E203', 'IA102', 78, '6e.jpg', 3),
(7, 'AA1', 'A101', 167, 'am.jpg', 1);

-- --------------------------------------------------------

--
-- Table structure for table `addquestion`
--

CREATE TABLE IF NOT EXISTS `addquestion` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `question` varchar(255) NOT NULL,
  `quesid` int(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=41 ;

--
-- Dumping data for table `addquestion`
--

INSERT INTO `addquestion` (`id`, `question`, `quesid`) VALUES
(3, 'How would you rate the ease of booking your flight: excellent, good, average, or bad?		  ', 1),
(4, 'Was the check-in process smooth and efficient: excellent, good, average, or bad?					\r\n				  ', 1),
(5, 'Were the in-flight entertainment options satisfactory: excellent, good, average, or bad?		  ', 1),
(6, 'How would you rate the clarity of the pre-flight safety instructions: excellent, good, average, or bad?				\r\n				  ', 1),
(7, 'How would you rate the professionalism of the cabin crew: excellent, good, average, or bad?	\r\n				  ', 2),
(8, 'Were the cabin crew members courteous and helpful throughout the flight: excellent, good, average, or bad?				\r\n				  ', 2),
(9, 'Did the cabin crew respond promptly to passenger requests: excellent, good, average, or bad?					\r\n				  ', 2),
(10, 'How would you rate the communication skills of the cabin crew: excellent, good, average, or bad?					\r\n				  ', 2),
(11, 'How would you rate the quality of the main meal served during your flight: excellent, good, average, or bad?					\r\n				  ', 3),
(12, 'Were the snack options provided satisfying: excellent, good, average, or bad?					\r\n				  ', 3),
(13, 'How would you rate the freshness of the food items offered: excellent, good, average, or bad?					\r\n				  ', 3),
(14, 'Were there any issues with the quantity of food provided: excellent, good, average, or bad?				\r\n				  ', 3),
(15, 'How would you rate the airlines communication and updates before your flight', 1),
(16, 'how was your experience with online check-in?', 1),
(17, 'how do you rate the security screeening process', 1),
(18, 'how do you rate the in-flight entertainment system', 1),
(19, 'How do you rate the temperature and ventilation in the cabin', 1),
(20, 'how satisfied were you with the amount of legroom and persona; space', 1),
(21, 'how would you rate your overall experience with this airline?', 1),
(23, 'how would you rate presentation of the food\r\n', 3),
(24, 'how would you rate the packaging of the food items served', 3),
(25, 'how would you rate the appropriateness of the meal serving times during the flight', 3),
(26, 'how would you rate the quality of the coffee and tea served on board', 3),
(27, 'how do you rate the availability of refills for beverages during the flight', 3),
(28, 'how would you rate the quality of the desserts served', 3),
(29, 'how would you rate the attentiveness of the crew in addressing your food-related requests?', 3),
(30, 'how do you rate the temperature of the food(hot meals served hot,cold meals served cold)', 3),
(31, 'how would you rate the cleanliness of the meal utensils and trays', 3),
(32, 'how would you rate the flight attendants handling of safety demonstrations', 2),
(33, 'how would you rate the flight attendants apperance and presentation', 2),
(34, 'how would you rate the flight attendants handling of turbulence or other in-flight issues', 2),
(35, 'how would you rate the assistance provided by flight attendants to passengers with special needs', 2),
(36, 'how would you rate the overall demeanor and attitude of the flight attendants', 2),
(37, 'how would you rate the clarity of the announcements made by the flight attendants', 2),
(38, 'how do you rate the flight attendants handling of  any issues or complaints', 2),
(39, 'how do you rate the visibility and availability of flight attendants throughout the flight', 2);

-- --------------------------------------------------------

--
-- Table structure for table `addreview`
--

CREATE TABLE IF NOT EXISTS `addreview` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `cusid` int(10) NOT NULL,
  `cusname` varchar(20) NOT NULL,
  `flid` int(10) NOT NULL,
  `date` varchar(30) NOT NULL,
  `mark` int(20) NOT NULL,
  `description` varchar(1000) NOT NULL,
  `ag_id` int(10) NOT NULL,
  `st` int(11) NOT NULL,
  `st1` int(11) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=5 ;

--
-- Dumping data for table `addreview`
--

INSERT INTO `addreview` (`id`, `cusid`, `cusname`, `flid`, `date`, `mark`, `description`, `ag_id`, `st`, `st1`) VALUES
(1, 1, 'anu', 3, '2024-06-12', 38, 'online check-in system is bad it takes more time flight booking system is very confusing, over all bad service', 2, 1, 0),
(2, 1, 'anu', 5, '2024-06-12', 92, 'provide good quality food.', 3, 0, 2),
(3, 1, 'anu', 3, '2024-06-25', 45, 'Lorem Ipsum dolor sit', 2, 0, 0),
(4, 1, 'anu', 5, '2024-06-25', 80, 'Lorem ipsum', 3, 0, 0);

-- --------------------------------------------------------

--
-- Table structure for table `logtb`
--

CREATE TABLE IF NOT EXISTS `logtb` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `email` varchar(30) NOT NULL,
  `password` varchar(30) NOT NULL,
  `utype` varchar(10) NOT NULL,
  `status` int(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=15 ;

--
-- Dumping data for table `logtb`
--

INSERT INTO `logtb` (`id`, `email`, `password`, `utype`, `status`) VALUES
(1, 'admin@gmail.com', 'admin', 'admin', 1),
(2, 'anu@gmail.com', 'anu123', 'user', 1),
(3, 'john@gmail.com', 'john123', 'user', 1),
(4, 'akhil@gmail.com', 'akhil123', 'user', 1),
(6, 'emirates@gmail.com', 'em@123', 'agency', 1),
(7, 'indian@gmail.com', 'in@123', 'agency', 1),
(8, 'aa@gmail.com', 'aa@12', 'agency', 1),
(9, 'sharon@gmail.com', 'sharon123', 'user', 1),
(11, 'gouthami@gmail.com', '123', 'user', 1),
(12, 'john@gmail.com', 'john123', 'user', 1),
(13, 'delta@gmail.com', 'delta', 'agency', 1),
(14, 'vp@gmail.com', '123', 'user', 1);

-- --------------------------------------------------------

--
-- Table structure for table `registertb`
--

CREATE TABLE IF NOT EXISTS `registertb` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `age` int(10) NOT NULL,
  `contact` varchar(10) NOT NULL,
  `email` varchar(30) NOT NULL,
  `password` varchar(20) NOT NULL,
  `photo` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=9 ;

--
-- Dumping data for table `registertb`
--

INSERT INTO `registertb` (`id`, `name`, `age`, `contact`, `email`, `password`, `photo`) VALUES
(1, 'anu', 23, '9876787656', 'anu@gmail.com', 'anu123', 'testimonial-1.jpg'),
(2, 'john', 28, '8767876567', 'john@gmail.com', 'john123', 'testimonial-2.jpg'),
(3, 'akhil', 35, '9876544567', 'akhil@gmail.com', 'akhil123', 'testimonial-3.jpg'),
(5, 'sharon', 23, '9856434567', 'sharon@gmail.com', 'sharon123', 'testimonial-3.jpg'),
(7, 'John', 24, '8958685785', 'john@gmail.com', 'john123', 't7.jpg'),
(8, 'Vishnu Patel', 32, '8976452135', 'vp@gmail.com', '123', 'bigstock-Hand-Farmer-With-Mobile-Phone-229389619 (1).jpg');

-- --------------------------------------------------------

--
-- Table structure for table `reply`
--

CREATE TABLE IF NOT EXISTS `reply` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `rep` varchar(100) NOT NULL,
  `uid` varchar(100) NOT NULL,
  `aid` varchar(100) NOT NULL,
  `rid` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `reply`
--

INSERT INTO `reply` (`id`, `rep`, `uid`, `aid`, `rid`) VALUES
(1, 'Thank you for your valuable review.', '1', 'admin', '2'),
(2, 'Thank you, choose us on your next flight.', '1', 'indian@gmail.com', '2');

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
