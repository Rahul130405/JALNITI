
import os
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, g
import smtplib
from email.mime.text import MIMEText
import random
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'local-ai-voice-chatbot-main'))
from chatbot_text_only import SimpleChatBot

import os
import requests

app = Flask(__name__)
app.secret_key = os.urandom(24)

local_chatbot = SimpleChatBot(config_path="config.json")



OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY", "YOUR_API_KEY_HERE")
OPENWEATHER_BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
OPENWEATHER_FORECAST_URL = "http://api.openweathermap.org/data/2.5/forecast"

# Translations dictionary
TRANSLATIONS = {
    'en': {
        'welcome': 'JALNITI AI',
        'tagline': 'Your virtual assistant for groundwater conditions.',
        'getStarted': 'Get Started',
        'dashboard': 'Dashboard',
        'dataExplorer': 'Data Explorer',
        'educationalMode': 'Educational Mode',
        'logout': 'Logout',
        'aiChatbot': 'AI Chatbot',
        'groundwaterCharts': 'Groundwater Charts',
        'weather': 'Weather',
        'in': 'in',
        'temperature': 'Temperature',
        'feelsLike': 'Feels like',
        'minTemp': 'Min Temp',
        'maxTemp': 'Max Temp',
        'humidity': 'Humidity',
        'pressure': 'Pressure',
        'windSpeed': 'Wind Speed',
        'description': 'Description',
        'couldNotFetchWeather': 'Could not fetch weather data for',
        'theSelectedLocation': 'the selected location',
        'districtSelector': 'District Selector',


        'authentication': 'Authentication',
        'enterYourGmail': 'Enter your Gmail address',
        'sendOtp': 'Send OTP',
        'verifyOtp': 'Verify OTP',
        'otpSentTo': 'An OTP has been sent to',
        'enterOtp': 'Enter OTP',
        'verify': 'Verify',
        'dataExplorerForResearchers': 'Data Explorer for Researchers',
        'dataExplorerWelcome': 'Welcome to the JALNITI AI Data Explorer. This section is designed for researchers and policymakers to delve deep into groundwater data.',
        'keyFeatures': 'Key Features:',
        'advancedFilters': 'Advanced Filters:',
        'advancedFiltersDesc': 'Filter data by district, block, year, season, and various groundwater parameters (e.g., depth, quality indicators).',
        'dataVisualization': 'Data Visualization:',
        'dataVisualizationDesc': 'Generate custom charts and graphs to visualize trends and patterns in groundwater levels and quality.',
        'comparativeAnalysis': 'Comparative Analysis:',
        'comparativeAnalysisDesc': 'Compare groundwater data across different districts or time periods.',
        'exportOptions': 'Export Options:',
        'exportOptionsDesc': 'Export filtered and visualized data to CSV or Excel formats for further analysis.',
        'sourceData': 'Source Data:',
        'sourceDataDesc': 'Access raw data from sources like CGWB (Central Ground Water Board) and other relevant agencies.',
        'notePlaceholder': '(Note: This is a placeholder. Actual data integration and interactive features will be implemented in future phases.)',
        'educationalModeTitle': 'Educational Mode',
        'educationalModeWelcome': 'Welcome to the JALNITI AI Educational Mode. Here you can learn about various aspects of groundwater and water conservation.',
        'learningModules': 'Learning Modules:',
        'understandingAquifers': 'Understanding Aquifers:',
        'understandingAquifersDesc': 'What are aquifers, how do they work, and why are they important?',
        'groundwaterRecharge': 'Groundwater Recharge:',
        'groundwaterRechargeDesc': 'Learn about natural and artificial methods of replenishing groundwater.',
        'waterConservation': 'Water Conservation Techniques:',
        'waterConservationDesc': 'Discover practical tips and strategies for conserving water in agriculture and daily life.',
        'groundwaterQuality': 'Groundwater Quality:',
        'groundwaterQualityDesc': 'Understand factors affecting water quality and its impact on health and crops.',
        'interactiveFeatures': 'Interactive Features:',
        'gamifiedQuizzes': 'Gamified Quizzes:',
        'gamifiedQuizzesDesc': 'Test your knowledge with fun and engaging quizzes.',
        'practicalTips': 'Practical Tips:',
        'practicalTipsDesc': 'Get actionable advice on sustainable water management.',
        'caseStudies': 'Case Studies:',
        'caseStudiesDesc': 'Explore real-world examples of successful groundwater management.',
        'advancedTopics': 'Advanced Topics',
        'groundwaterModeling': 'Groundwater Modeling:',
        'groundwaterModelingDesc': 'How to use numerical models to simulate groundwater systems and predict future trends.',
        'isotopeHydrology': 'Isotope Hydrology:',
        'isotopeHydrologyDesc': 'The use of stable and radioactive isotopes to track water sources and their cycles.',
        'managedAquiferRecharge': 'Managed Aquifer Recharge (MAR):',
        'managedAquiferRechargeDesc': 'Introduction to deliberate groundwater recharge techniques to augment groundwater resources.',
        'glossary': 'Glossary',
        'aquiferTerm': 'Aquifer:',
        'aquiferTermDesc': 'An underground layer of water-bearing permeable rock, fractured rock, or unconsolidated materials (gravel, sand, or silt) from which groundwater can be extracted.',
        'waterTableTerm': 'Water Table:',
        'waterTableTermDesc': 'The surface below which the ground is saturated with groundwater.',
        'permeabilityTerm': 'Permeability:',
        'permeabilityTermDesc': 'The ability of a material to allow fluids to pass through it.',
        'porosityTerm': 'Porosity:',
        'porosityTermDesc': 'The percentage of void spaces in a rock or sediment.',
        'artesianWellTerm': 'Artesian Well:',
        'artesianWellTermDesc': 'A well drilled into a confined aquifer where the water is under sufficient pressure to rise above the aquifer itself.',
        'geolocationDenied': 'Geolocation denied or unavailable. Please select a district.',
        'geolocationNotSupported': 'Geolocation is not supported by this browser.',
        'invalidOtp': 'Invalid OTP. Please try again.',
        'errorFetchingWeather': 'Could not fetch weather data for {}. Please try again later.',
        'invalidWeatherData': 'Invalid weather data received for {}.',
        'unexpectedWeatherError': 'An unexpected error occurred for {}.',
        'noMessageProvided': 'No message provided',
        'invalidChatbotResponse': 'Could not get a valid response from the chatbot. Please try again later.',
        'errorCommunicatingWithGemini': 'Error communicating with Gemini AI API: {}',
        'unexpectedChatbotError': 'An unexpected error occurred with the chatbot.',
        'errorListingGeminiModels': 'Error listing Gemini models: {}',
        'errorGettingGeolocation': 'Error getting geolocation:',
        'errorFetchingWeatherDataByDistrict': 'Error fetching weather data by district:',
        'errorFetchingWeatherDataByCoords': 'Error fetching weather data by coordinates:',
        'errorDecodingJsonWeather': 'Error decoding JSON for weather data for {}:',
        'errorDecodingJsonWeatherCoords': 'Error decoding JSON for weather data for coords ({}, {}):',
        'errorFetchingWeatherCoords': 'Error fetching weather data for coords ({}, {}):',
        'unexpectedErrorWeatherCoords': 'An unexpected error occurred while fetching weather for coords ({}, {}):',
        'errorFetchingBotResponse': 'Error fetching bot response:',
        'sorryTroubleConnectingAI': 'Sorry, I am having trouble connecting to the AI.',
        'you': 'You',
        'bot': 'Bot',
        'error': 'Error',
        'currentLocation': 'Current Location',
        'errorCommunicatingWithAI': 'Error communicating with AI: {}',
        'guest_login_button': 'Continue as Guest',
        'noDistrictProvided': 'No district provided.',
        'noCoordsProvided': 'No coordinates provided.',
        'connectionErrorWeather': 'Connection error fetching weather for {}. Please check your internet connection.',
        'timeoutErrorWeather': 'Timeout fetching weather for {}. Please try again.',
        'connectionErrorWeatherCoords': 'Connection error fetching weather for coords ({}, {}). Please check your internet connection.',
        'timeoutErrorWeatherCoords': 'Timeout fetching weather for coords ({}, {}). Please try again.',
        'invalidWeatherDataCoords': 'Invalid weather data received for coords ({}, {}).',
        'district_Amritsar': 'Amritsar',
        'district_Barnala': 'Barnala',
        'district_Bathinda': 'Bathinda',
        'district_Faridkot': 'Faridkot',
        'district_FatehgarhSahib': 'Fatehgarh Sahib',
        'district_Fazilka': 'Fazilka',
        'district_Ferozepur': 'Ferozepur',
        'district_Gurdaspur': 'Gurdaspur',
        'district_Hoshiarpur': 'Hoshiarpur',
        'district_Jalandhar': 'Jalandhar',
        'district_Kapurthala': 'Kapurthala',
        'district_Ludhiana': 'Ludhiana',
        'district_Mansa': 'Mansa',
        'district_Moga': 'Moga',
        'district_Muktsar': 'Muktsar',
        'district_Pathankot': 'Pathankot',
        'district_Patiala': 'Patiala',
        'district_Rupnagar': 'Rupnagar',
        'district_Sangrur': 'Sangrur',
        'district_ShaheedBhagatSinghNagar': 'Shaheed Bhagat Singh Nagar',
        'district_SriMuktsarSahib': 'Sri Muktsar Sahib',
        'district_TarnTaran': 'Tarn Taran',
        'dataSourcesAndMethodologies': 'Data Sources and Methodologies',
        'cgwbIntro': 'The Central Ground Water Board (CGWB) is a national apex agency under the Ministry of Water Resources, Government of India, responsible for providing scientific inputs for management, exploration, monitoring, assessment, augmentation, and regulation of groundwater resources of the country.',
        'cgwbDataCollection': 'CGWB Data Collection:',
        'cgwbDataCollectionDesc': 'CGWB collects groundwater data through a network of observation wells across the country. This includes periodic monitoring of water levels, water quality (physical, chemical, and biological parameters), and conducting hydrogeological surveys. Data is collected manually and through automated digital water level recorders.',
        'ingresIntro': 'The Integrated Groundwater Resources Estimation System (INGRES)',
        'ingresIntroDesc': 'is a comprehensive system developed to facilitate the assessment and management of groundwater resources. It integrates various data sources and models to provide a holistic view of groundwater availability and usage.',
        'ingresDataIntegration': 'INGRES Data Integration:',
        'ingresDataIntegrationDesc': 'INGRES integrates data from multiple sources, including CGWB, state groundwater departments, remote sensing data, and meteorological data. It uses advanced algorithms and hydrological models to estimate groundwater recharge, discharge, and overall water balance.',
        'dataQualityAndValidation': 'Data Quality and Validation:',
        'dataQualityAndValidationDesc': 'Both CGWB and INGRES emphasize rigorous data quality control and validation processes. Data undergoes multiple levels of checks for consistency, accuracy, and completeness before being used for assessment and reporting.',
        'cgwbAndIngresInDepth': 'CGWB and INGRES: In-depth',
        'cgwbAndIngresIntro': 'Understanding the roles of the Central Ground Water Board (CGWB) and the Integrated Groundwater Resources Estimation System (INGRES) is crucial for comprehensive groundwater management.',
        'cgwbRole': 'CGWBs Role in Education:',
        'cgwbRoleDesc': 'Beyond data collection, CGWB plays a vital role in educating the public and stakeholders about groundwater resources. They conduct awareness programs, publish reports, and provide guidelines for sustainable groundwater use and conservation. Their scientific studies form the basis for many educational initiatives.',
        'ingresEducationalValue': 'INGRES Educational Value:',
        'ingresEducationalValueDesc': 'INGRES, by integrating diverse data and models, serves as an excellent educational tool. It demonstrates how complex hydrological systems are analyzed and managed. Understanding INGRES helps in appreciating the multi-disciplinary approach required for effective groundwater resource assessment and planning.',
        'dataToKnowledge': 'From Data to Knowledge:',
        'dataToKnowledgeDesc': 'Both organizations transform raw data into actionable knowledge. CGWBs extensive monitoring network provides the foundational data, while INGRES processes and models this data to offer insights into groundwater dynamics, helping in informed decision-making and educational outreach.',
        'authenticationFailed': 'Authentication failed. Please check your SMTP username and password.',
        'couldNotConnectSmtp': 'Could not connect to the SMTP server. Please check server address and port.',
        'smtpError': 'An SMTP error occurred while sending the email.',
        'unexpectedError': 'An unexpected error occurred:'
    },
    'hi': {
        'welcome': 'जलनीति एआई',
        'tagline': 'भूजल की स्थिति के लिए आपका वर्चुअल सहायक।',
        'getStarted': 'शुरू हो जाओ',
        'dashboard': 'डैशबोर्ड',
        'dataExplorer': 'डेटा एक्सप्लोरर',
        'educationalMode': 'शैक्षिक मोड',
        'logout': 'लॉग आउट',
        'aiChatbot': 'एआई चैटबॉट',
        'groundwaterCharts': 'भूजल चार्ट',
        'weather': 'मौसम',
        'in': 'में',
        'temperature': 'तापमान',
        'feelsLike': 'जैसा लगता है',
        'minTemp': 'न्यूनतम तापमान',
        'maxTemp': 'अधिकतम तापमान',
        'humidity': 'आर्द्रता',
        'pressure': 'दबाव',
        'windSpeed': 'हवा की गति',
        'description': 'विवरण',
        'couldNotFetchWeather': 'मौसम डेटा प्राप्त नहीं किया जा सका',
        'theSelectedLocation': 'चयनित स्थान',
        'districtSelector': 'जिला चयनकर्ता',

        'authentication': 'प्रमाणीकरण',
        'enterYourGmail': 'अपना जीमेल पता दर्ज करें',
        'sendOtp': 'ओटीपी भेजें',
        'verifyOtp': 'ओटीपी सत्यापित करें',
        'otpSentTo': 'एक ओटीपी भेजा गया है',
        'enterOtp': 'ओटीपी दर्ज करें',
        'verify': 'सत्यापित करें',
        'dataExplorerForResearchers': 'शोधकर्ताओं के लिए डेटा एक्सप्लोरर',
        'dataExplorerWelcome': 'जलनीति एआई डेटा एक्सप्लोरर में आपका स्वागत है। यह खंड शोधकर्ताओं और नीति निर्माताओं के लिए भूजल डेटा में गहराई से जाने के लिए डिज़ाइन किया गया है।',
        'keyFeatures': 'मुख्य विशेषताएं:',
        'advancedFilters': 'उन्नत फ़िल्टर:',
        'advancedFiltersDesc': 'जिले, ब्लॉक, वर्ष, मौसम और विभिन्न भूजल मापदंडों (जैसे, गहराई, गुणवत्ता संकेतक) द्वारा डेटा फ़िल्टर करें।',
        'dataVisualization': 'डेटा विज़ुअलाइज़ेशन:',
        'dataVisualizationDesc': 'भूजल स्तर और गुणवत्ता में रुझानों और पैटर्न की कल्पना करने के लिए कस्टम चार्ट और ग्राफ़ जेनरेट करें।',
        'comparativeAnalysis': 'तुलनात्मक विश्लेषण:',
        'comparativeAnalysisDesc': 'विभिन्न जिलों या समय अवधियों में भूजल डेटा की तुलना करें।',
        'exportOptions': 'निर्यात विकल्प:',
        'exportOptionsDesc': 'आगे के विश्लेषण के लिए फ़िल्टर किए गए और विज़ुअलाइज़ किए गए डेटा को सीएसवी या एक्सेल प्रारूपों में निर्यात करें।',
        'sourceData': 'स्रोत डेटा:',
        'sourceDataDesc': 'सीजीडब्ल्यूबी (केंद्रीय भूजल बोर्ड) और अन्य संबंधित एजेंसियों जैसे स्रोतों से कच्चा डेटा एक्सेस करें।',
        'notePlaceholder': '(नोट: यह एक प्लेसहोल्डर है। वास्तविक डेटा एकीकरण और इंटरैक्टिव सुविधाओं को भविष्य के चरणों में लागू किया जाएगा।)',
        'educationalModeTitle': 'शैक्षिक मोड',
        'educationalModeWelcome': 'जलनीति एआई शैक्षिक मोड में आपका स्वागत है। यहां आप भूजल और जल संरक्षण के विभिन्न पहलुओं के बारे में जान सकते हैं।',
        'learningModules': 'शिक्षण मॉड्यूल:',
        'understandingAquifers': 'जलभृतों को समझना:',
        'understandingAquifersDesc': 'जलभृत क्या हैं, वे कैसे काम करते हैं, और वे क्यों महत्वपूर्ण हैं?',
        'groundwaterRecharge': 'भूजल पुनर्भरण:',
        'groundwaterRechargeDesc': 'भूजल को फिर से भरने के प्राकृतिक और कृत्रिम तरीकों के बारे में जानें।',
        'waterConservation': 'जल संरक्षण तकनीकें:',
        'waterConservationDesc': 'कृषि और दैनिक जीवन में पानी बचाने के लिए व्यावहारिक सुझाव और रणनीतियाँ खोजें।',
        'groundwaterQuality': 'भूजल गुणवत्ता:',
        'groundwaterQualityDesc': 'पानी की गुणवत्ता को प्रभावित करने वाले कारकों और स्वास्थ्य और फसलों पर इसके प्रभाव को समझें।',
        'interactiveFeatures': 'इंटरैक्टिव विशेषताएं:',
        'gamifiedQuizzes': 'गेमिफाइड क्विज़:',
        'gamifiedQuizzesDesc': 'मजेदार और आकर्षक क्विज़ के साथ अपने ज्ञान का परीक्षण करें।',
        'practicalTips': 'व्यावहारिक सुझाव:',
        'practicalTipsDesc': 'स्थायी जल प्रबंधन पर कार्रवाई योग्य सलाह प्राप्त करें।',
        'caseStudies': 'केस स्टडीज:',
        'caseStudiesDesc': 'सफल भूजल प्रबंधन के वास्तविक दुनिया के उदाहरणों का अन्वेषण करें।',
        'advancedTopics': 'उन्नत विषय',
        'groundwaterModeling': 'भूजल मॉडलिंग:',
        'groundwaterModelingDesc': 'भूजल प्रणालियों का अनुकरण करने और भविष्य के रुझानों की भविष्यवाणी करने के लिए संख्यात्मक मॉडल का उपयोग कैसे करें।',
        'isotopeHydrology': 'आइसोटोप हाइड्रोलॉजी:',
        'isotopeHydrologyDesc': 'जल स्रोतों और उनके चक्रों को ट्रैक करने के लिए स्थिर और रेडियोधर्मी आइसोटोप का उपयोग।',
        'managedAquiferRecharge': 'प्रबंधित जलभृत पुनर्भरण (एमएआर):',
        'managedAquiferRechargeDesc': 'भूजल संसाधनों को बढ़ाने के लिए जानबूझकर भूजल पुनर्भरण तकनीकों का परिचय।',
        'glossary': 'शब्दावली',
        'aquiferTerm': 'जलभृत:',
        'aquiferTermDesc': 'एक भूमिगत परत जिसमें जलभृत चट्टान, फ्रैक्चर चट्टान, या असंगठित सामग्री (बजरी, रेत, गाद) होती है जिससे भूजल निकाला जा सकता है।',
        'waterTableTerm': 'जल स्तर:',
        'waterTableTermDesc': 'वह सतह जिसके नीचे मिट्टी या चट्टानें भूजल से संतृप्त होती हैं।',
        'permeabilityTerm': 'पारगम्यता:',
        'permeabilityTermDesc': 'एक सामग्री की क्षमता जिसके माध्यम से तरल पदार्थ गुजर सकते हैं।',
        'porosityTerm': 'सरंध्रता:',
        'porosityTermDesc': 'एक चट्टान या तलछट में छिद्रों या रिक्तियों का प्रतिशत।',
        'artesianWellTerm': 'आर्टेसियन कुआँ:',
        'artesianWellTermDesc': 'एक कुआँ जो एक सीमित जलभृत में ड्रिल किया जाता है जहाँ पानी प्राकृतिक रूप से सतह पर दबाव में उगता है।',
        'geolocationDenied': 'भू-स्थान अस्वीकृत या अनुपलब्ध। कृपया एक जिला चुनें।',
        'geolocationNotSupported': 'इस ब्राउज़र में भू-स्थान समर्थित नहीं है।',
        'invalidOtp': 'अमान्य ओटीपी। कृपया पुनः प्रयास करें।',
        'errorFetchingWeather': '{} के लिए मौसम डेटा प्राप्त नहीं किया जा सका। कृपया बाद में पुनः प्रयास करें।',
        'invalidWeatherData': '{} के लिए अमान्य मौसम डेटा प्राप्त हुआ।',
        'unexpectedWeatherError': '{} के लिए एक अप्रत्याशित त्रुटि हुई।',
        'noMessageProvided': 'कोई संदेश प्रदान नहीं किया गया',
        'invalidChatbotResponse': 'चैटबॉट से वैध प्रतिक्रिया नहीं मिल सकी। कृपया बाद में पुनः प्रयास करें।',
        'errorCommunicatingWithGemini': 'जेमिनी एआई एपीआई के साथ संचार में त्रुटि: {}',
        'unexpectedChatbotError': 'चैटबॉट के साथ एक अप्रत्याशित त्रुटि हुई।',
        'errorListingGeminiModels': 'जेमिनी मॉडल सूचीबद्ध करने में त्रुटि: {}',
        'errorGettingGeolocation': 'भू-स्थान प्राप्त करने में त्रुटि:',
        'errorFetchingWeatherDataByDistrict': 'जिले के अनुसार मौसम डेटा प्राप्त करने में त्रुटि:',
        'errorFetchingWeatherDataByCoords': 'निर्देशांक द्वारा मौसम डेटा प्राप्त करने में त्रुटि:',
        'errorDecodingJsonWeather': '{} के लिए मौसम डेटा के लिए JSON डीकोड करने में त्रुटि:',
        'errorDecodingJsonWeatherCoords': 'निर्देशांक ({}, {}) के लिए मौसम डेटा के लिए JSON डीकोड करने में त्रुटि:',
        'errorFetchingWeatherCoords': 'निर्देशांक ({}, {}) के लिए मौसम डेटा प्राप्त करने में त्रुटि:',
        'unexpectedErrorWeatherCoords': 'निर्देशांक ({}, {}) के लिए मौसम प्राप्त करते समय एक अप्रत्याशित त्रुटि हुई:',
        'errorFetchingBotResponse': 'बॉट प्रतिक्रिया प्राप्त करने में त्रुटि:',
        'sorryTroubleConnectingAI': 'क्षमा करें, मुझे एआई से कनेक्ट करने में समस्या हो रही है।',
        'you': 'आप',
        'bot': 'बॉट',
        'error': 'त्रुटि',
        'currentLocation': 'वर्तमान स्थान',
        'errorCommunicatingWithAI': 'एआई से संचार में त्रुटि: {}',
        'guest_login_button': 'अतिथि के रूप में जारी रखें',
        'noDistrictProvided': 'कोई जिला प्रदान नहीं किया गया।',
        'noCoordsProvided': 'कोई निर्देशांक प्रदान नहीं किए गए।',
        'connectionErrorWeather': '{} के लिए मौसम प्राप्त करने में कनेक्शन त्रुटि। कृपया अपना इंटरनेट कनेक्शन जांचें।',
        'timeoutErrorWeather': '{} के लिए मौसम प्राप्त करने में समय समाप्त। कृपया पुनः प्रयास करें।',
        'connectionErrorWeatherCoords': 'निर्देशांक ({}, {}) के लिए मौसम प्राप्त करने में कनेक्शन त्रुटि। कृपया अपना इंटरनेट कनेक्शन जांचें।',
        'timeoutErrorWeatherCoords': 'निर्देशांक ({}, {}) के लिए मौसम प्राप्त करने में समय समाप्त। कृपया पुनः प्रयास करें।',
        'invalidWeatherDataCoords': 'निर्देशांक ({}, {}) के लिए अमान्य मौसम डेटा प्राप्त हुआ।',
        'district_Amritsar': 'अमृतसर',
        'district_Barnala': 'बरनाला',
        'district_Bathinda': 'बठिंडा',
        'district_Faridkot': 'फरीदकोट',
        'district_FatehgarhSahib': 'फतेहगढ़ साहिब',
        'district_Fazilka': 'फाजिल्का',
        'district_Ferozepur': 'फिरोजपुर',
        'district_Gurdaspur': 'गुरदासपुर',
        'district_Hoshiarpur': 'होशियारपुर',
        'district_Jalandhar': 'जालंधर',
        'district_Kapurthala': 'कपूरथला',
        'district_Ludhiana': 'लुधियाना',
        'district_Mansa': 'मानसा',
        'district_Moga': 'मोगा',
        'district_Muktsar': 'मुक्तसर',
        'district_Pathankot': 'पठानकोट',
        'district_Patiala': 'पटियाला',
        'district_Rupnagar': 'रूपनगर',
        'district_Sangrur': 'संगरूर',
        'district_ShaheedBhagatSinghNagar': 'शहीद भगत सिंह नगर',
        'district_SriMuktsarSahib': 'श्री मुक्तसर साहिब',
        'district_TarnTaran': 'तरन तारन',
        'authenticationFailed': 'प्रमाणीकरण विफल। कृपया अपना SMTP उपयोगकर्ता नाम और पासवर्ड जांचें।',
        'couldNotConnectSmtp': 'SMTP सर्वर से कनेक्ट नहीं हो सका। कृपया सर्वर पता और पोर्ट जांचें।',
        'smtpError': 'ईमेल भेजते समय एक SMTP त्रुटि हुई।',
        'unexpectedError': 'एक अप्रत्याशित त्रुटि हुई:'
    },
    'pa': {
        'welcome': 'ਜਲਨੀਤੀ ਏਆਈ',
        'tagline': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੀਆਂ ਸਥਿਤੀਆਂ ਲਈ ਤੁਹਾਡਾ ਵਰਚੁਅਲ ਸਹਾਇਕ।',
        'getStarted': 'ਸ਼ੁਰੂ ਕਰੋ',
        'dashboard': 'ਡੈਸ਼ਬੋਰਡ',
        'dataExplorer': 'ਡਾਟਾ ਐਕਸਪਲੋਰਰ',
        'educationalMode': 'ਵਿਦਿਅਕ ਮੋਡ',
        'logout': 'ਲੌਗ ਆਉਟ',
        'aiChatbot': 'ਏਆਈ ਚੈਟਬੋਟ',
        'groundwaterCharts': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਚਾਰਟ',
        'weather': 'ਮੌਸਮ',
        'in': 'ਵਿੱਚ',
        'temperature': 'ਤਾਪਮਾਨ',
        'feelsLike': 'ਮਹਿਸੂਸ ਹੁੰਦਾ ਹੈ',
        'minTemp': 'ਘੱਟੋ-ਘੱਟ ਤਾਪਮਾਨ',
        'maxTemp': 'ਵੱਧ ਤੋਂ ਵੱਧ ਤਾਪਮਾਨ',
        'humidity': 'ਨਮੀ',
        'pressure': 'ਦਬਾਅ',
        'windSpeed': 'ਹਵਾ ਦੀ ਗਤੀ',
        'description': 'ਵਰਣਨ',
        'couldNotFetchWeather': 'ਮੌਸਮ ਦਾ ਡਾਟਾ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਿਆ',
        'theSelectedLocation': 'ਚੁਣੀ ਗਈ ਥਾਂ',
        'districtSelector': 'ਜ਼ਿਲ੍ਹਾ ਚੋਣਕਾਰ',

        'authentication': 'ਪ੍ਰਮਾਣਿਕਤਾ',
        'enterYourGmail': 'ਆਪਣਾ ਜੀਮੇਲ ਪਤਾ ਦਰਜ ਕਰੋ',
        'sendOtp': 'ਓਟੀਪੀ ਭੇਜੋ',
        'verifyOtp': 'ਓਟੀਪੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ',
        'otpSentTo': 'ਇੱਕ ਓਟੀਪੀ ਭੇਜਿਆ ਗਿਆ ਹੈ',
        'enterOtp': 'ਓਟੀਪੀ ਦਰਜ ਕਰੋ',
        'verify': 'ਪੁਸ਼ਟੀ ਕਰੋ',
        'dataExplorerForResearchers': 'ਖੋਜਕਰਤਾਵਾਂ ਲਈ ਡਾਟਾ ਐਕਸਪਲੋਰਰ',
        'dataExplorerWelcome': 'ਜਲਨੀਤੀ ਏਆਈ ਡਾਟਾ ਐਕਸਪਲੋਰਰ ਵਿੱਚ ਤੁਹਾਡਾ ਸੁਆਗਤ ਹੈ। ਇਹ ਭਾਗ ਖੋਜਕਰਤਾਵਾਂ ਅਤੇ ਨੀਤੀ ਨਿਰਮਾਤਾਵਾਂ ਲਈ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਡਾਟਾ ਵਿੱਚ ਡੂੰਘਾਈ ਨਾਲ ਜਾਣ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ।',
        'keyFeatures': 'ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:',
        'advancedFilters': 'ਉੱਨਤ ਫਿਲਟਰ:',
        'advancedFiltersDesc': 'ਜ਼ਿਲ੍ਹੇ, ਬਲਾਕ, ਸਾਲ, ਮੌਸਮ ਅਤੇ ਵੱਖ-ਵੱਖ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਮਾਪਦੰਡਾਂ (ਜਿਵੇਂ ਕਿ ਡੂੰਘਾਈ, ਗੁਣਵੱਤਾ ਸੂਚਕ) ਦੁਆਰਾ ਡਾਟਾ ਫਿਲਟਰ ਕਰੋ।',
        'dataVisualization': 'ਡਾਟਾ ਵਿਜ਼ੂਅਲਾਈਜ਼ੇਸ਼ਨ:',
        'dataVisualizationDesc': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਪੱਧਰਾਂ ਅਤੇ ਗੁਣਵੱਤਾ ਵਿੱਚ ਰੁਝਾਨਾਂ ਅਤੇ ਪੈਟਰਨਾਂ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਕਸਟਮ ਚਾਰਟ ਅਤੇ ਗ੍ਰਾਫ ਤਿਆਰ ਕਰੋ।',
        'comparativeAnalysis': 'ਤੁਲਨਾਤਮਕ ਵਿਸ਼ਲੇਸ਼ਣ:',
        'comparativeAnalysisDesc': 'ਵੱਖ-ਵੱਖ ਜ਼ਿਲ੍ਹਿਆਂ ਜਾਂ ਸਮੇਂ ਦੀਆਂ ਮਿਆਦਾਂ ਵਿੱਚ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਡਾਟਾ ਦੀ ਤੁਲਨਾ ਕਰੋ।',
        'exportOptions': 'ਨਿਰਯਾਤ ਵਿਕਲਪ:',
        'exportOptionsDesc': 'ਹੋਰ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਫਿਲਟਰ ਕੀਤੇ ਅਤੇ ਦਰਸਾਏ ਗਏ ਡਾਟਾ ਨੂੰ CSV ਜਾਂ ਐਕਸਲ ਫਾਰਮੈਟਾਂ ਵਿੱਚ ਨਿਰਯਾਤ ਕਰੋ।',
        'sourceData': 'ਸਰੋਤ ਡਾਟਾ:',
        'sourceDataDesc': 'CGWB (ਕੇਂਦਰੀ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਬੋਰਡ) ਅਤੇ ਹੋਰ ਸੰਬੰਧਿਤ ਏਜੰਸੀਆਂ ਵਰਗੇ ਸਰੋਤਾਂ ਤੋਂ ਕੱਚੇ ਡਾਟਾ ਤੱਕ ਪਹੁੰਚ ਕਰੋ।',
        'notePlaceholder': '(ਨੋਟ: ਇਹ ਇੱਕ ਪਲੇਸਹੋਲਡਰ ਹੈ। ਅਸਲ ਡਾਟਾ ਇਕੀਕਰਨ ਅਤੇ ਇੰਟਰਐਕਟਿਵ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਭਵਿੱਖ ਦੇ ਪੜਾਵਾਂ ਵਿੱਚ ਲਾਗੂ ਕੀਤੀਆਂ ਜਾਣਗੀਆਂ।)',
        'educationalModeTitle': 'ਵਿਦਿਅਕ ਮੋਡ',
        'educationalModeWelcome': 'ਜਲਨੀਤੀ ਏਆਈ ਵਿਦਿਅਕ ਮੋਡ ਵਿੱਚ ਤੁਹਾਡਾ ਸੁਆਗਤ ਹੈ। ਇੱਥੇ ਤੁਸੀਂ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਅਤੇ ਜਲ ਸੰਭਾਲ ਦੇ ਵੱਖ-ਵੱਖ ਪਹਿਲੂਆਂ ਬਾਰੇ ਸਿੱਖ ਸਕਦੇ ਹੋ।',
        'learningModules': 'ਸਿੱਖਣ ਦੇ ਮੋਡਿਊਲ:',
        'understandingAquifers': 'ਜਲਭੰਡਾਰਾਂ ਨੂੰ ਸਮਝਣਾ:',
        'understandingAquifersDesc': 'ਜਲਭੰਡਾਰ ਕੀ ਹਨ, ਉਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ, ਅਤੇ ਉਹ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹਨ?',
        'groundwaterRecharge': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦਾ ਰੀਚਾਰਜ:',
        'groundwaterRechargeDesc': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਨੂੰ ਭਰਨ ਦੇ ਕੁਦਰਤੀ ਅਤੇ ਨਕਲੀ ਤਰੀਕਿਆਂ ਬਾਰੇ ਜਾਣੋ।',
        'waterConservation': 'ਜਲ ਸੰਭਾਲ ਤਕਨੀਕਾਂ:',
        'waterConservationDesc': 'ਖੇਤੀਬਾੜੀ ਅਤੇ ਰੋਜ਼ਾਨਾ ਜੀਵਨ ਵਿੱਚ ਪਾਣੀ ਦੀ ਸੰਭਾਲ ਲਈ ਵਿਹਾਰਕ ਸੁਝਾਅ ਅਤੇ ਰਣਨੀਤੀਆਂ ਦੀ ਖੋਜ ਕਰੋ।',
        'groundwaterQuality': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੀ ਗੁਣਵੱਤਾ:',
        'groundwaterQualityDesc': 'ਪਾਣੀ ਦੀ ਗੁਣਵੱਤਾ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਕਾਰਕਾਂ ਅਤੇ ਸਿਹਤ ਅਤੇ ਫਸਲਾਂ ਤੇ ਇਸਦੇ ਪ੍ਰਭਾਵ ਨੂੰ ਸਮਝੋ।',
        'interactiveFeatures': 'ਇੰਟਰਐਕਟਿਵ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:',
        'gamifiedQuizzes': 'ਗੇਮੀਫਾਈਡ ਕਵਿਜ਼:',
        'gamifiedQuizzesDesc': 'ਮਜ਼ੇਦਾਰ ਅਤੇ ਆਕਰਸ਼ਕ ਕਵਿਜ਼ਾਂ ਨਾਲ ਆਪਣੇ ਗਿਆਨ ਦੀ ਜਾਂਚ ਕਰੋ।',
        'practicalTips': 'ਵਿਹਾਰਕ ਸੁਝਾਅ:',
        'practicalTipsDesc': 'ਟਿਕਾਊ ਜਲ ਪ੍ਰਬੰਧਨ ਤੇ ਕਾਰਵਾਈਯੋਗ ਸਲਾਹ ਪ੍ਰਾਪਤ ਕਰੋ।',
        'caseStudies': 'ਕੇਸ ਸਟੱਡੀਜ਼:',
        'caseStudiesDesc': 'ਸਫਲ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਪ੍ਰਬੰਧਨ ਦੇ ਅਸਲ-ਸੰਸਾਰ ਉਦਾਹਰਣਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।',
        'advancedTopics': 'ਉੱਨਤ ਵਿਸ਼ੇ',
        'groundwaterModeling': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦਾ ਮਾਡਲਿੰਗ:',
        'groundwaterModelingDesc': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਨਕਲ ਕਰਨ ਅਤੇ ਭਵਿੱਖ ਦੇ ਰੁਝਾਨਾਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਨ ਲਈ ਸੰਖਿਆਤਮਕ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰੀਏ।',
        'isotopeHydrology': 'ਆਈਸੋਟੋਪ ਹਾਈਡ੍ਰੋਲੋਜੀ:',
        'isotopeHydrologyDesc': 'ਪਾਣੀ ਦੇ ਸਰੋਤਾਂ ਅਤੇ ਉਹਨਾਂ ਦੇ ਚੱਕਰਾਂ ਨੂੰ ਟਰੈਕ ਕਰਨ ਲਈ ਸਥਿਰ ਅਤੇ ਰੇਡੀਓਐਕਟਿਵ ਆਈਸੋਟੋਪ ਦੀ ਵਰਤੋਂ।',
        'managedAquiferRecharge': 'ਪ੍ਰਬੰਧਿਤ ਜਲਭੰਡਾਰ ਰੀਚਾਰਜ (ਐਮਏਆਰ):',
        'managedAquiferRechargeDesc': 'ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਸਰੋਤਾਂ ਨੂੰ ਵਧਾਉਣ ਲਈ ਜਾਣਬੁੱਝ ਕੇ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਰੀਚਾਰਜ ਤਕਨੀਕਾਂ ਦੀ ਜਾਣ-ਪਛਾਣ।',
        'glossary': 'ਸ਼ਬਦਾਵਲੀ',
        'aquiferTerm': 'ਜਲਭੰਡਾਰ:',
        'aquiferTermDesc': 'ਇੱਕ ਭੂਮੀਗਤ ਪਰਤ ਜਿਸ ਵਿੱਚ ਜਲਭੰਡਾਰ ਚੱਟਾਨ, ਫ੍ਰੈਕਚਰ ਚੱਟਾਨ, ਜਾਂ ਅਸੰਗਠਿਤ ਸਮੱਗਰੀ (ਬਜਰੀ, ਰੇਤ, ਗਾਦ) ਹੁੰਦੀ ਹੈ ਜਿਸ ਤੋਂ ਧਰਤੀ ਹੇਠਲਾ ਪਾਣੀ ਕੱਢਿਆ ਜਾ ਸਕਦਾ ਹੈ।',
        'waterTableTerm': 'ਪਾਣੀ ਦਾ ਪੱਧਰ:',
        'waterTableTermDesc': 'ਉਹ ਸਤਹ ਜਿਸ ਦੇ ਹੇਠਾਂ ਮਿੱਟੀ ਜਾਂ ਚੱਟਾਨਾਂ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਨਾਲ ਸੰਤ੍ਰਿਪਤ ਹੁੰਦੀਆਂ ਹਨ।',
        'permeabilityTerm': 'ਪਾਰਦਰਸ਼ੀਤਾ:',
        'permeabilityTermDesc': 'ਇੱਕ ਸਮੱਗਰੀ ਦੀ ਸਮਰੱਥਾ ਜਿਸ ਰਾਹੀਂ ਤਰਲ ਪਦਾਰਥ ਲੰਘ ਸਕਦੇ ਹਨ।',
        'porosityTerm': 'ਪੋਰੋਸਿਟੀ:',
        'porosityTermDesc': 'ਇੱਕ ਚੱਟਾਨ ਜਾਂ ਤਲਛਟ ਵਿੱਚ ਛੇਕਾਂ ਜਾਂ ਖਾਲੀ ਥਾਵਾਂ ਦਾ ਪ੍ਰਤੀਸ਼ਤ।',
        'artesianWellTerm': 'ਆਰਟੇਸੀਅਨ ਖੂਹ:',
        'artesianWellTermDesc': 'ਇੱਕ ਖੂਹ ਜੋ ਇੱਕ ਸੀਮਤ ਜਲਭੰਡਾਰ ਵਿੱਚ ਡ੍ਰਿਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜਿੱਥੇ ਪਾਣੀ ਕੁਦਰਤੀ ਤੌਰ ਤੇ ਸਤਹ ਤੇ ਦਬਾਅ ਵਿੱਚ ਉੱਗਦਾ ਹੈ।',
        'authenticationFailed': 'ਪ੍ਰਮਾਣਿਕਤਾ ਅਸਫਲ। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣਾ SMTP ਉਪਭੋਗਤਾ ਨਾਮ ਅਤੇ ਪਾਸਵਰਡ ਦੇਖੋ।',
        'couldNotConnectSmtp': 'SMTP ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਹੋ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਸਰਵਰ ਪਤਾ ਅਤੇ ਪੋਰਟ ਦੇਖੋ।',
        'smtpError': 'ਈਮੇਲ ਭੇਜਣ ਵੇਲੇ ਇੱਕ SMTP ਗਲਤੀ ਆਈ।',
        'unexpectedError': 'ਇੱਕ ਅਚਾਨਕ ਗਲਤੀ ਆਈ:'
    },
    'gu': {
        'geolocationDenied': 'ਭੂ-ਸਥਾਨ ਅਸਵੀਕਾਰ ਜਾਂ ਅਣਉਪਲਬਧ। ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ ਜ਼ਿਲ੍ਹਾ ਚੁਣੋ।',
        'geolocationNotSupported': 'ਇਸ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਭੂ-ਸਥਾਨ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ।',
        'invalidOtp': 'ਗਲਤ ਓਟੀਪੀ। ਕਿਰਪਾ ਕਰਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
        'errorFetchingWeather': '{} ਲਈ ਮੌਸਮ ਦਾ ਡਾਟਾ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਬਾਅਦ ਵਿੱਚ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
        'invalidWeatherData': '{} ਲਈ ਅਵੈਧ ਮੌਸਮ ਡਾਟਾ ਪ੍ਰਾਪਤ ਹੋਇਆ।',
        'unexpectedWeatherError': '{} ਲਈ ਇੱਕ ਅਣਕਿਆਸੀ ਗਲਤੀ ਹੋਈ।',
        'noMessageProvided': 'ਕੋਈ ਸੁਨੇਹਾ ਪ੍ਰਦਾਨ ਨਹੀਂ ਕੀਤਾ ਗਿਆ',
        'invalidChatbotResponse': 'ਚੈਟਬੋਟ ਤੋਂ ਵੈਧ ਜਵਾਬ ਪ੍ਰਾਪਤ ਨਹੀਂ ਹੋ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਬਾਅਦ ਵਿੱਚ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
        'errorCommunicatingWithGemini': 'ਜੇਮਿਨੀ ਏਆਈ ਏਪੀਆਈ ਨਾਲ ਸੰਚਾਰ ਵਿੱਚ ਗਲਤੀ: {}',
        'unexpectedChatbotError': 'ਚੈਟਬੋਟ ਨਾਲ ਇੱਕ ਅਣਕਿਆਸੀ ਗਲਤੀ ਹੋਈ।',
        'errorListingGeminiModels': 'ਜੇਮਿਨੀ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਵਿੱਚ ਗਲਤੀ: {}',
        'errorGettingGeolocation': 'ਭੂ-ਸਥਾਨ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'errorFetchingWeatherDataByDistrict': 'ਜ਼ਿਲ੍ਹੇ ਦੁਆਰਾ ਮੌਸਮ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'errorFetchingWeatherDataByCoords': 'ਕੋਆਰਡੀਨੇਟਸ ਦੁਆਰਾ ਮੌਸਮ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'errorDecodingJsonWeather': '{} ਲਈ ਮੌਸਮ ਡਾਟਾ ਲਈ JSON ਡੀਕੋਡ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'errorDecodingJsonWeatherCoords': 'ਕੋਆਰਡੀਨੇਟਸ ({}, {}) ਲਈ ਮੌਸਮ ਡਾਟਾ ਲਈ JSON ਡੀਕੋਡ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'errorFetchingWeatherCoords': 'ਕੋਆਰਡੀਨੇਟਸ ({}, {}) ਲਈ ਮੌਸਮ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'unexpectedErrorWeatherCoords': 'ਕੋਆਰਡੀਨੇਟਸ ({}, {}) ਲਈ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਦੇ ਸਮੇਂ ਇੱਕ ਅਣਕਿਆਸੀ ਗਲਤੀ ਹੋਈ:',
        'errorFetchingBotResponse': 'ਬੋਟ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਗਲਤੀ:',
        'sorryTroubleConnectingAI': 'ਮਾਫ ਕਰਨਾ, ਮੈਨੂੰ ਏਆਈ ਨਾਲ ਜੁੜਨ ਵਿੱਚ ਮੁਸ਼ਕਲ ਆ ਰਹੀ ਹੈ।',
        'you': 'ਤੁਸੀਂ',
        'bot': 'ਬੋਟ',
        'error': 'ਗਲਤੀ',
        'currentLocation': 'ਮੌਜੂਦਾ ਸਥਾਨ',
        'errorCommunicatingWithAI': 'ਏਆਈ ਨਾਲ ਸੰਚਾਰ ਵਿੱਚ ਗਲਤੀ: {}',
        'guest_login_button': 'ਮਹਿਮਾਨ ਵਜੋਂ ਜਾਰੀ ਰੱਖੋ',
        'noDistrictProvided': 'ਕੋਈ ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਦਾਨ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।',
        'noCoordsProvided': 'ਕੋਈ ਨਿਰਦੇਸ਼ਾਂਕ ਪ੍ਰਦਾਨ ਨਹੀਂ ਕੀਤੇ ਗਏ।',
        'connectionErrorWeather': '{} ਲਈ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਕੁਨੈਕਸ਼ਨ ਗਲਤੀ। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣਾ ਇੰਟਰਨੈਟ ਕਨੈਕਸ਼ਨ ਜਾਂਚੋ।',
        'timeoutErrorWeather': '{} ਲਈ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਸਮਾਂ ਸਮਾਪਤ। ਕਿਰਪਾ ਕਰਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
        'connectionErrorWeatherCoords': 'ਨਿਰਦੇਸ਼ਾਂਕ ({}, {}) ਲਈ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਕੁਨੈਕਸ਼ਨ ਗਲਤੀ। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣਾ ਇੰਟਰਨੈਟ ਕਨੈਕਸ਼ਨ ਜਾਂਚੋ।',
        'timeoutErrorWeatherCoords': 'ਨਿਰਦੇਸ਼ਾਂਕ ({}, {}) ਲਈ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਨ ਵਿੱਚ ਸਮਾਂ ਸਮਾਪਤ। ਕਿਰਪਾ ਕਰਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
        'invalidWeatherDataCoords': 'ਨਿਰਦੇਸ਼ਾਂਕ ({}, {}) ਲਈ ਅਵੈਧ ਮੌਸਮ ਡਾਟਾ ਪ੍ਰਾਪਤ ਹੋਇਆ।',
        'district_Amritsar': 'ਅੰਮ੍ਰਿਤਸਰ',
        'district_Barnala': 'ਬਰਨਾਲਾ',
        'district_Bathinda': 'ਬਠਿੰਡਾ',
        'district_Faridkot': 'ਫਰੀਦਕੋਟ',
        'district_FatehgarhSahib': 'ਫਤਿਹਗੜ੍ਹ ਸਾਹਿਬ',
        'district_Fazilka': 'ਫਾਜ਼ਿਲਕਾ',
        'district_Ferozepur': 'ਫਿਰੋਜ਼ਪੁਰ',
        'district_Gurdaspur': 'ਗੁਰਦਾਸਪੁਰ',
        'district_Hoshiarpur': 'ਹੁਸ਼ਿਆਰਪੁਰ',
        'district_Jalandhar': 'ਜਲੰਧਰ',
        'district_Kapurthala': 'ਕਪੂਰਥਲਾ',
        'district_Ludhiana': 'ਲੁਧਿਆਣਾ',
        'district_Mansa': 'ਮਾਨਸਾ',
        'district_Moga': 'ਮੋਗਾ',
        'district_Muktsar': 'ਮੁਕਤਸਰ',
        'district_Pathankot': 'ਪਠਾਨਕੋਟ',
        'district_Patiala': 'ਪਟਿਆਲਾ',
        'district_Rupnagar': 'ਰੂਪਨਗਰ',
        'district_Sangrur': 'ਸੰਗਰੂਰ',
        'district_ShaheedBhagatSinghNagar': 'ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਨਗਰ',
        'district_SriMuktsarSahib': 'ਸ੍ਰੀ ਮੁਕਤਸਰ ਸਾਹਿਬ',
        'district_TarnTaran': 'ਤਰਨ ਤਾਰਨ',
        'authenticationFailed': 'ਪ੍ਰਮਾਣਿਕਤਾ ਅਸਫਲ। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣਾ SMTP ਉਪਭੋਗਤਾ ਨਾਮ ਅਤੇ ਪਾਸਵਰਡ ਦੇਖੋ।',
        'couldNotConnectSmtp': 'SMTP ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਹੋ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਸਰਵਰ ਪਤਾ ਅਤੇ ਪੋਰਟ ਦੇਖੋ।',
        'smtpError': 'ਈਮੇਲ ਭੇਜਣ ਵੇਲੇ ਇੱਕ SMTP ਗਲਤੀ ਆਈ।',
        'unexpectedError': 'ਇੱਕ ਅਚਾਨਕ ਗਲਤੀ ਆਈ:'
    },
    'gu': {
        'welcome': 'જલનીતિ AI',
        'tagline': 'ભૂગર્ભજળની સ્થિતિ માટે તમારો વર્ચ્યુઅલ સહાયક.',
        'getStarted': 'શરૂ કરો',
        'dashboard': 'ડેશબોર્ડ',
        'dataExplorer': 'ડેટા એક્સપ્લોરર',
        'educationalMode': 'શૈક્ષણિક મોડ',
        'logout': 'લૉગઆઉટ',
        'aiChatbot': 'AI ચેટબોટ',
        'groundwaterCharts': 'ભૂગર્ભજળ ચાર્ટ્સ',
        'weather': 'હવામાન',
        'in': 'માં',
        'temperature': 'તાપમાન',
        'feelsLike': 'જેવું લાગે છે',
        'minTemp': 'ન્યૂનતમ તાપમાન',
        'maxTemp': 'મહત્તમ તાપમાન',
        'humidity': 'ભેજ',
        'pressure': 'દબાણ',
        'windSpeed': 'પવનની ગતિ',
        'description': 'વર્ણન',
        'couldNotFetchWeather': 'માટે હવામાન ડેટા મેળવી શકાયો નથી',
        'theSelectedLocation': 'પસંદ કરેલ સ્થાન',
        'districtSelector': 'જિલ્લા પસંદગીકાર',

        'authentication': 'પ્રમાણીકરણ',
        'enterYourGmail': 'તમારું Gmail સરનામું દાખલ કરો',
        'sendOtp': 'OTP મોકલો',
        'verifyOtp': 'OTP ચકાસો',
        'otpSentTo': 'એક OTP મોકલવામાં આવ્યો છે',
        'enterOtp': 'OTP દાખલ કરો',
        'verify': 'ચકાસો',
        'dataExplorerForResearchers': 'સંશોધકો માટે ડેટા એક્સપ્લોરર',
        'dataExplorerWelcome': 'જલનીતિ AI ડેટા એક્સપ્લોરરમાં આપનું સ્વાગત છે. આ વિભાગ સંશોધકો અને નીતિ નિર્માતાઓ માટે ભૂગર્ભજળ ડેટામાં ઊંડાણપૂર્વક અભ્યાસ કરવા માટે રચાયેલ છે.',
        'keyFeatures': 'મુખ્ય વિશેષતાઓ:',
        'advancedFilters': 'અદ્યતન ફિલ્ટર્સ:',
        'advancedFiltersDesc': 'જિલ્લા, બ્લોક, વર્ષ, ઋતુ અને વિવિધ ભૂગર્ભજળ પરિમાણો (દા.ત., ઊંડાઈ, ગુણવત્તા સૂચકાંકો) દ્વારા ડેટા ફિલ્ટર કરો.',
        'dataVisualization': 'ડેટા વિઝ્યુલાઇઝેશન:',
        'dataVisualizationDesc': 'ભૂગર્ભજળના સ્તરો અને ગુણવત્તામાં વલણો અને પેટર્નને વિઝ્યુઅલાઈઝ કરવા માટે કસ્ટમ ચાર્ટ્સ અને ગ્રાફ્સ બનાવો.',
        'comparativeAnalysis': 'તુલનાત્મક વિશ્લેષણ:',
        'comparativeAnalysisDesc': 'વિવિધ જિલ્લાઓ અથવા સમયગાળામાં ભૂગર્ભજળ ડેટાની તુલના કરો.',
        'exportOptions': 'નિકાસ વિકલ્પો:',
        'exportOptionsDesc': 'વધુ વિશ્લેષણ માટે ફિલ્ટર કરેલા અને વિઝ્યુઅલાઈઝ કરેલા ડેટાને CSV અથવા એક્સેલ ફોર્મેટમાં નિકાસ કરો.',
        'sourceData': 'સ્રોત ડેટા:',
        'sourceDataDesc': 'CGWB (સેન્ટ્રલ ગ્રાઉન્ડ વોટર બોર્ડ) અને અન્ય સંબંધિત એજન્સીઓ જેવા સ્રોતોમાંથી કાચા ડેટાને ઍક્સેસ કરો.',
        'notePlaceholder': '(નોંધ: આ એક પ્લેસહોલ્ડર છે. વાસ્તવિક ડેટા એકીકરણ અને ઇન્ટરેક્ટિવ સુવિધાઓ ભવિષ્યના તબક્કામાં લાગુ કરવામાં આવશે.)',
        'educationalModeTitle': 'શૈક્ષણિક મોડ',
        'educationalModeWelcome': 'જલનીતિ AI શૈક્ષણિક મોડમાં આપનું સ્વાગત છે. અહીં તમે ભૂગર્ભજળ અને જળ સંરક્ષણના વિવિધ પાસાઓ વિશે શીખી શકો છો.',
        'learningModules': 'શીખવાના મોડ્યુલો:',
        'understandingAquifers': 'જલભરને સમજવું:',
        'understandingAquifersDesc': 'જલભર શું છે, તે કેવી રીતે કાર્ય કરે છે અને તે શા માટે મહત્વપૂર્ણ છે?',
        'groundwaterRecharge': 'ભૂગર્ભજળ રિચાર્જ:',
        'groundwaterRechargeDesc': 'ભૂગર્ભજળને ફરી ભરવાની કુદરતી અને કૃત્રિમ પદ્ધતિઓ વિશે જાણો.',
        'waterConservation': 'જળ સંરક્ષણ તકનીકો:',
        'waterConservationDesc': 'ખેતી અને દૈનિક જીવનમાં પાણી બચાવવા માટે વ્યવહારુ ટીપ્સ અને વ્યૂહરચનાઓ શોધો.',
        'groundwaterQuality': 'ભૂગર્ભજળની ગુણવત્તા:',
        'groundwaterQualityDesc': 'પાણીની ગુણવત્તાને અસર કરતા પરિબળો અને આરોગ્ય અને પાક પર તેની અસરને સમજો.',
        'interactiveFeatures': 'ઇન્ટરેક્ટિવ સુવિધાઓ:',
        'gamifiedQuizzes': 'ગેમિફાઇડ ક્વિઝ:',
        'gamifiedQuizzesDesc': 'મનોરંજક અને આકર્ષક ક્વિઝ સાથે તમારા જ્ઞાનનું પરીક્ષણ કરો.',
        'practicalTips': 'વ્યવહારુ ટીપ્સ:',
        'practicalTipsDesc': 'ટકાઉ જળ વ્યવસ્થાપન પર કાર્યવાહી કરી શકાય તેવી સલાહ મેળવો.',
        'caseStudies': 'કેસ સ્ટડીઝ:',
        'caseStudiesDesc': 'સફળ ભૂગર્ભજળ વ્યવસ્થાપનના વાસ્તવિક-વિશ્વના ઉદાહરણોનું અન્વેષણ કરો.',
        'advancedTopics': 'અદ્યતન વિષયો',
        'groundwaterModeling': 'ભૂગર્ભજળ મોડેલિંગ:',
        'groundwaterModelingDesc': 'ભૂગર્ભજળ પ્રણાલીઓનું અનુકરણ કરવા અને ભવિષ્યના વલણોની આગાહી કરવા માટે સંખ્યાત્મક મોડેલોનો ઉપયોગ કેવી રીતે કરવો.',
        'isotopeHydrology': 'આઇસોટોપ હાઇડ્રોલોજી:',
        'isotopeHydrologyDesc': 'જળ સ્ત્રોતો અને તેમના ચક્રને ટ્રેક કરવા માટે સ્થિર અને રેડિયોએક્ટિવ આઇસોટોપનો ઉપયોગ.',
        'managedAquiferRecharge': 'વ્યવસ્થાપિત જલભર રિચાર્જ (MAR):',
        'managedAquiferRechargeDesc': 'ભૂગર્ભજળ સંસાધનો વધારવા માટે ઇરાદાપૂર્વકની ભૂગર્ભજળ રિચાર્જ તકનીકોનો પરિચય.',
        'glossary': 'શબ્દાવલિ',
        'aquiferTerm': 'જલભર:',
        'aquiferTermDesc': 'એક ભૂગર્ભ સ્તર જેમાં જલભર ખડક, ફ્રેક્ચર ખડક, અથવા અસંગઠિત સામગ્રી (કાંકરી, રેતી, કાંપ) હોય છે જેમાંથી ભૂગર્ભજળ કાઢી શકાય છે.',
        'waterTableTerm': 'જળ સ્તર:',
        'waterTableTermDesc': 'તે સપાટી જેની નીચે માટી અથવા ખડકો ભૂગર્ભજળથી સંતૃપ્ત હોય છે.',
        'permeabilityTerm': 'પારગમ્યતા:',
        'permeabilityTermDesc': 'એક સામગ્રીની ક્ષમતા જેના દ્વારા પ્રવાહી પસાર થઈ શકે છે.',
        'porosityTerm': 'છિદ્રાળુતા:',
        'porosityTermDesc': 'એક ખડક અથવા કાંપમાં છિદ્રો અથવા ખાલી જગ્યાઓની ટકાવારી.',
        'artesianWellTerm': 'આર્ટેસિયન કૂવો:',
        'artesianWellTermDesc': 'એક કૂવો જે એક સીમિત જલભરમાં ડ્રિલ કરવામાં આવે છે જ્યાં પાણી કુદરતી રીતે સપાટી પર દબાણમાં વધે છે.',
        'geolocationDenied': 'ભૂ-સ્થાન નકારવામાં આવ્યું અથવા અનુપલબ્ધ. કૃપા કરીને એક જિલ્લો પસંદ કરો.',
        'geolocationNotSupported': 'આ બ્રાઉઝરમાં ભૂ-સ્થાન સમર્થિત નથી.',
        'invalidOtp': 'અમાન્ય OTP. કૃપા કરીને ફરી પ્રયાસ કરો.',
        'errorFetchingWeather': '{} માટે હવામાન ડેટા મેળવી શકાયો નથી. કૃપા કરીને પછીથી ફરી પ્રયાસ કરો.',
        'invalidWeatherData': '{} માટે અમાન્ય હવામાન ડેટા પ્રાપ્ત થયો.',
        'unexpectedWeatherError': '{} માટે એક અણધારી ભૂલ આવી.',
        'noMessageProvided': 'કોઈ સંદેશ પ્રદાન કર્યો નથી',
        'invalidChatbotResponse': 'ચેટબોટમાંથી માન્ય પ્રતિસાદ મેળવી શકાયો નથી. કૃપા કરીને પછીથી ફરી પ્રયાસ કરો.',
        'errorCommunicatingWithGemini': 'જેમિની AI API સાથે વાતચીત કરવામાં ભૂલ: {}',
        'unexpectedChatbotError': 'ચેટબોટ સાથે એક અણધારી ભૂલ આવી.',
        'errorListingGeminiModels': 'જેમિની મોડેલોની સૂચિ બનાવવામાં ભૂલ: {}',
        'errorGettingGeolocation': 'ભૂ-સ્થਾਨ મેળવવામાં ભૂલ:',
        'errorFetchingWeatherDataByDistrict': 'જિલ્લા દ્વારા હવામાન ડેટા મેળવવામાં ભૂલ:',
        'errorFetchingWeatherDataByCoords': 'કોઓર્ડિનેટ્સ દ્વારા હવામાન ડેટા મેળવવામાં ભૂલ:',
        'errorDecodingJsonWeather': '{} માટે હવામાન ડેટા માટે JSON ડીકોડ કરવામાં ભૂલ:',
        'errorDecodingJsonWeatherCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે હવામાન ડેટા માટે JSON ડીકોડ કરવામાં ભૂલ:',
        'errorFetchingWeatherCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે હવામાન ડેટા મેળવવામાં ભૂલ:',
        'unexpectedErrorWeatherCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે હવામાન મેળવતી વખતે એક અણધારી ભૂલ આવી:',
        'errorFetchingBotResponse': 'બૉટ પ્રતિસાદ મેળવવામાં ભૂલ:',
        'sorryTroubleConnectingAI': 'માફ કરશો, મને AI સાથે કનેક્ટ કરવામાં મુશ્કેલી આવી રહી છે.',
        'you': 'તમે',
        'bot': 'બૉટ',
        'error': 'ભૂલ',
        'currentLocation': 'વર્તમાન સ્થાન',
        'errorCommunicatingWithAI': 'AI સાથે કનેક્ટ કરવામાં ભૂલ: {}',
        'guest_login_button': 'અતિથિ તરીકે ચાલુ રાખો',
        'noDistrictProvided': 'કોઈ જિલ્લો પ્રદાન કર્યો નથી.',
        'noCoordsProvided': 'કોઈ કોઓર્ડિનેટ્સ પ્રદાન કર્યા નથી.',
        'connectionErrorWeather': '{} માટે હવામાન મેળવવામાં કનેક્શન ભૂલ. કૃપા કરીને તમારું ઇન્ટરનેટ કનેક્શન તપાસો.',
        'timeoutErrorWeather': '{} માટે હવામાન મેળવવામાં સમય સમાપ્ત. કૃપા કરીને ફરી પ્રયાસ કરો.',
        'connectionErrorWeatherCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે હવામાન મેળવવામાં કનેક્શન ભૂલ. કૃપા કરીને તમારું ઇન્ટરનેટ કનેક્શન તપાસો.',
        'timeoutErrorWeatherCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે હવામાન મેળવવામાં સમય સમાપ્ત. કૃપા કરીને ફરી પ્રયાસ કરો.',
        'invalidWeatherDataCoords': 'કોઓર્ડિનેટ્સ ({}, {}) માટે અમાન્ય હવામાન ડેટા પ્રાપ્ત થયો.',
        'district_Amritsar': 'અમૃતસર',
        'district_Barnala': 'બરનાલા',
        'district_Bathinda': 'બઠિંદા',
        'district_Faridkot': 'ફરીદકોટ',
        'district_FatehgarhSahib': 'ફતેહગઢ સાહિબ',
        'district_Fazilka': 'ફાઝિલ્કા',
        'district_Ferozepur': 'ફિરોઝપુર',
        'district_Gurdaspur': 'ગુરદાસપુર',
        'district_Hoshiarpur': 'હોશિયારપુર',
        'district_Jalandhar': 'જલંધર',
        'district_Kapurthala': 'કપુરથલા',
        'district_Ludhiana': 'લુધિયાણા',
        'district_Mansa': 'માનસા',
        'district_Moga': 'મોગા',
        'district_Muktsar': 'મુક્તસર',
        'district_Pathankot': 'પઠાણકોટ',
        'district_Patiala': 'પટિયાલા',
        'district_Rupnagar': 'રૂપનગર',
        'district_Sangrur': 'સંગરુર',
        'district_ShaheedBhagatSinghNagar': 'શહીદ ભગત સિંહ નગર',
        'district_SriMuktsarSahib': 'શ્રી મુક્તસર સાહિબ',
        'district_TarnTaran': 'તરન તારન',
        'authenticationFailed': 'પ્રમાણીકરણ નિષ્ફળ. કૃપા કરીને તમારું SMTP વપરાશકર્તા નામ અને પાસવર્ડ તપાસો.',
        'couldNotConnectSmtp': 'SMTP સર્વર સાથે કનેક્ટ થઈ શક્યું નથી. કૃપા કરીને સર્વર સરનામું અને પોર્ટ તપાસો.',
        'smtpError': 'ઇમેઇલ મોકલતી વખતે SMTP ભૂલ આવી.',
        'unexpectedError': 'એક અણધારી ભૂલ આવી:'
    },
    'ta': {
        'welcome': 'ஜல்நீதி AI',
        'tagline': 'நிலத்தடி நீர் நிலைமைகளுக்கான உங்கள் மெய்நிகர் உதவியாளர்.',
        'getStarted': 'தொடங்கு',
        'dashboard': 'டாஷ்போர்டு',
        'dataExplorer': 'தரவு எக்ஸ்ப்ளோரர்',
        'educationalMode': 'கல்வி முறை',
        'logout': 'வெளியேறு',
        'aiChatbot': 'AI சாட்போட்',
        'groundwaterCharts': 'நிலத்தடி நீர் வரைபடங்கள்',
        'weather': 'வானிலை',
        'in': 'இல்',
        'temperature': 'வெப்பநிலை',
        'feelsLike': 'உணரப்படுவது போல',
        'minTemp': 'குறைந்தபட்ச வெப்பநிலை',
        'maxTemp': 'அதிகபட்ச வெப்பநிலை',
        'humidity': 'ஈரப்பதம்',
        'pressure': 'அழுத்தம்',
        'windSpeed': 'காற்றின் வேகம்',
        'description': 'விளக்கம்',
        'couldNotFetchWeather': 'வானிலை தரவை மீட்டெடுக்க முடியவில்லை',
        'theSelectedLocation': 'தேர்ந்தெடுக்கப்பட்ட இடம்',
        'districtSelector': 'மாவட்டத் தேர்வாளர்',

        'authentication': 'அங்கீகாரம்',
        'enterYourGmail': 'உங்கள் Gmail முகவரியை உள்ளிடவும்',
        'sendOtp': 'OTP அனுப்பு',
        'verifyOtp': 'OTP சரிபார்க்கவும்',
        'otpSentTo': 'ஒரு OTP அனுப்பப்பட்டுள்ளது',
        'enterOtp': 'OTP ஐ உள்ளிடவும்',
        'verify': 'சரிபார்க்கவும்',
        'dataExplorerForResearchers': 'ஆராய்ச்சியாளர்களுக்கான தரவு எக்ஸ்ப்ளோரர்',
        'dataExplorerWelcome': 'ஜல்நீதி AI தரவு எக்ஸ்ப்ளோரருக்கு வரவேற்கிறோம். இந்த பகுதி ஆராய்ச்சியாளர்கள் மற்றும் கொள்கை வகுப்பாளர்கள் நிலத்தடி நீர் தரவை ஆழமாக ஆராய வடிவமைக்கப்பட்டுள்ளது.',
        'keyFeatures': 'முக்கிய அம்சங்கள்:',
        'advancedFilters': 'மேம்பட்ட வடிப்பான்கள்:',
        'advancedFiltersDesc': 'மாவட்டம், தொகுதி, ஆண்டு, பருவம் மற்றும் பல்வேறு நிலத்தடி நீர் அளவுருக்கள் (எ.கா., ஆழம், தர குறிகாட்டிகள்) மூலம் தரவை வடிகட்டவும்.',
        'dataVisualization': 'தரவு காட்சிப்படுத்தல்:',
        'dataVisualizationDesc': 'நிலத்தடி நீர் மட்டங்கள் மற்றும் தரத்தில் உள்ள போக்குகள் மற்றும் வடிவங்களை காட்சிப்படுத்த தனிப்பயன் வரைபடங்கள் மற்றும் வரைபடங்களை உருவாக்கவும்.',
        'comparativeAnalysis': 'ஒப்பீட்டு பகுப்பாய்வு:',
        'comparativeAnalysisDesc': 'வெவ்வேறு மாவட்டங்கள் அல்லது காலப்பகுதிகளில் நிலத்தடி நீர் தரவை ஒப்பிடவும்.',
        'exportOptions': 'ஏற்றுமதி விருப்பங்கள்:',
        'exportOptionsDesc': 'மேலும் பகுப்பாய்வுக்காக வடிகட்டப்பட்ட மற்றும் காட்சிப்படுத்தப்பட்ட தரவை CSV அல்லது எக்செல் வடிவங்களில் ஏற்றுமதி செய்யவும்.',
        'sourceData': 'மூல தரவு:',
        'sourceDataDesc': 'CGWB (மத்திய நிலத்தடி நீர் வாரியம்) மற்றும் பிற தொடர்புடைய நிறுவனங்கள் போன்ற மூலங்களிலிருந்து மூல தரவை அணுகவும்.',
        'notePlaceholder': '(குறிப்பு: இது ஒரு ஒதுக்கிடமாகும். உண்மையான தரவு ஒருங்கிணைப்பு மற்றும் ஊடாடும் அம்சங்கள் எதிர்கால கட்டங்களில் செயல்படுத்தப்படும்.)',
        'educationalModeTitle': 'கல்வி முறை',
        'educationalModeWelcome': 'ஜல்நீதி AI கல்வி முறைக்கு வரவேற்கிறோம். இங்கே நீங்கள் நிலத்தடி நீர் மற்றும் நீர் பாதுகாப்பு தொடர்பான பல்வேறு அம்சங்களைப் பற்றி அறியலாம்.',
        'learningModules': 'கற்றல் தொகுதிகள்:',
        'understandingAquifers': 'நிலத்தடி நீர் அடுக்குகளைப் புரிந்துகொள்வது:',
        'understandingAquifersDesc': 'நிலத்தடி நீர் அடுக்குகள் என்றால் என்ன, அவை எவ்வாறு செயல்படுகின்றன, அவை ஏன் முக்கியம்?',
        'groundwaterRecharge': 'நிலத்தடி நீர் மறுஊட்டம்:',
        'groundwaterRechargeDesc': 'நிலத்தடி நீரை நிரப்புவதற்கான இயற்கை மற்றும் செயற்கை முறைகளைப் பற்றி அறியவும்.',
        'waterConservation': 'நீர் பாதுகாப்பு நுட்பங்கள்:',
        'waterConservationDesc': 'விவசாயம் மற்றும் அன்றாட வாழ்க்கையில் நீரை சேமிப்பதற்கான நடைமுறை குறிப்புகள் மற்றும் உத்திகளைக் கண்டறியவும்.',
        'groundwaterQuality': 'நிலத்தடி நீர் தரம்:',
        'groundwaterQualityDesc': 'நீர் தரத்தை பாதிக்கும் காரணிகள் மற்றும் உடல்நலம் மற்றும் பயிர்கள் மீதான அதன் தாக்கத்தைப் புரிந்துகொள்ளவும்.',
        'interactiveFeatures': 'ஊடாடும் அம்சங்கள்:',
        'gamifiedQuizzes': 'விளையாட்டுமயமாக்கப்பட்ட வினாடி வினாக்கள்:',
        'gamifiedQuizzesDesc': 'வேடிக்கையான மற்றும் ஈர்க்கக்கூடிய வினாடி வினாக்கள் மூலம் உங்கள் அறிவை சோதிக்கவும்.',
        'practicalTips': 'நடைமுறை குறிப்புகள்:',
        'practicalTipsDesc': 'நிலையான நீர் மேலாண்மை குறித்த செயல்படக்கூடிய ஆலோசனையைப் பெறவும்.',
        'caseStudies': 'வழக்கு ஆய்வுகள்:',
        'caseStudiesDesc': 'வெற்றிகரமான நிலத்தடி நீர் மேலாண்மையின் நிஜ உலக எடுத்துக்காட்டுகளை ஆராயவும்।',
        'advancedTopics': 'மேம்பட்ட தலைப்புகள்',
        'groundwaterModeling': 'நிலத்தடி நீர் மாதிரியாக்கம்:',
        'groundwaterModelingDesc': 'நிலத்தடி நீர் அமைப்புகளை உருவகப்படுத்தவும் மற்றும் எதிர்கால போக்குகளை கணிக்கவும் எண் மாதிரிகளை எவ்வாறு பயன்படுத்துவது.',
        'isotopeHydrology': 'ஐசோடோப் ஹைட்ரோலஜி:',
        'isotopeHydrologyDesc': 'நீர் ஆதாரங்கள் மற்றும் அவற்றின் சுழற்சிகளைக் கண்காணிக்க நிலையான மற்றும் கதிரியக்க ஐசோடோப்புகளைப் பயன்படுத்துதல்.',
        'managedAquiferRecharge': 'மேலாண்மை செய்யப்பட்ட நீர்நிலை மறுஊட்டம் (MAR):',
        'managedAquiferRechargeDesc': 'நிலத்தடி நீர் வளங்களை மேம்படுத்த வேண்டுமென்றே நிலத்தடி நீர் மறுஊட்ட நுட்பங்களை அறிமுகப்படுத்துதல்.',
        'glossary': 'சொற்களஞ்சியம்',
        'aquiferTerm': 'நீர்நிலை:',
        'aquiferTermDesc': 'நிலத்தடி நீர் பிரித்தெடுக்கக்கூடிய நீர்நிலை பாறை, விரிசல் பாறை அல்லது ஒருங்கிணைக்கப்படாத பொருள் (சரளை, மணல், வண்டல்) கொண்ட ஒரு நிலத்தடி அடுக்கு.',
        'waterTableTerm': 'நீர் அட்டவணை:',
        'waterTableTermDesc': 'மண் அல்லது பாறைகள் நிலத்தடி நீரால் நிறைவுற்றிருக்கும் மேற்பரப்பு.',
        'permeabilityTerm': 'ஊடுருவல்:',
        'permeabilityTermDesc': 'ஒரு பொருள் திரவங்கள் வழியாக செல்லக்கூடிய திறன்.',
        'porosityTerm': 'துளைத்தன்மை:',
        'porosityTermDesc': 'ஒரு பாறை அல்லது வண்டலில் உள்ள துளைகள் அல்லது வெற்றிடங்களின் சதவீதம்.',
        'artesianWellTerm': 'ஆர்ட்டீசியன் கிணறு:',
        'artesianWellTermDesc': 'நீர் இயற்கையாகவே மேற்பரப்பில் அழுத்தத்தின் கீழ் உயரும் ஒரு கட்டுப்படுத்தப்பட்ட நீர்நிலையில் துளையிடப்பட்ட ஒரு கிணறு.',
        'geolocationDenied': 'புவிஇருப்பிடம் மறுக்கப்பட்டது அல்லது கிடைக்கவில்லை. தயவுசெய்து ஒரு மாவட்டத்தைத் தேர்ந்தெடுக்கவும்.',
        'geolocationNotSupported': 'இந்த உலாவியில் புவிஇருப்பிடம் ஆதரிக்கப்படவில்லை.',
        'invalidOtp': 'தவறான OTP. தயவுசெய்து மீண்டும் முயற்சிக்கவும்.',
        'errorFetchingWeather': '{} க்கான வானிலை தரவை மீட்டெடுக்க முடியவில்லை. தயவுசெய்து பின்னர் மீண்டும் முயற்சிக்கவும்.',
        'invalidWeatherData': '{} க்கான தவறான வானிலை தரவு பெறப்பட்டது.',
        'unexpectedWeatherError': '{} க்கான எதிர்பாராத பிழை ஏற்பட்டது.',
        'noMessageProvided': 'செய்தி வழங்கப்படவில்லை',
        'invalidChatbotResponse': 'சாட்போட்டிலிருந்து சரியான பதிலைப் பெற முடியவில்லை. தயவுசெய்து பின்னர் மீண்டும் முயற்சிக்கவும்.',
        'errorCommunicatingWithGemini': 'ஜெமினி AI API உடன் தொடர்பு கொள்வதில் பிழை: {}',
        'unexpectedChatbotError': 'சாட்போட்டுடன் எதிர்பாராத பிழை ஏற்பட்டது.',
        'errorListingGeminiModels': 'ஜெமினி மாதிரிகளை பட்டியலிடுவதில் பிழை: {}',
        'errorGettingGeolocation': 'புவிஇருப்பிடத்தைப் பெறுவதில் பிழை:',
        'errorFetchingWeatherDataByDistrict': 'மாவட்டம் வாரியாக வானிலை தரவை மீட்டெடுப்பதில் பிழை:',
        'errorFetchingWeatherDataByCoords': 'ஆள்கூறுகள் மூலம் வானிலை தரவை மீட்டெடுப்பதில் பிழை:',
        'errorDecodingJsonWeather': '{} க்கான வானிலை தரவுக்கான JSON ஐ டிகோட் செய்வதில் பிழை:',
        'errorDecodingJsonWeatherCoords': 'ஆள்கூறுகள் ({}, {}) க்கான வானிலை தரவுக்கான JSON ஐ டிகੋட் செய்வதில் பிழை:',
        'errorFetchingWeatherCoords': 'ஆள்கூறுகள் ({}, {}) க்கான வானிலை தரவை மீட்டெடுப்பதில் பிழை:',
        'unexpectedErrorWeatherCoords': 'ஆள்கூறுகள் ({}, {}) க்கான வானிலையைப் பெறும்போது எதிர்பாராத பிழை ஏற்பட்டது:',
        'errorFetchingBotResponse': 'போட் பதிலைப் பெறுவதில் பிழை:',
        'sorryTroubleConnectingAI': 'மன்னிக்கவும், AI உடன் இணைப்பதில் எனக்கு சிக்கல் உள்ளது.',
        'you': 'நீங்கள்',
        'bot': 'போட்',
        'error': 'பிழை',
        'currentLocation': 'தற்போதைய இடம்',
        'errorCommunicatingWithAI': 'AI உடன் தொடர்பு கொள்வதில் பிழை: {}',
        'guest_login_button': 'விருந்தினராக தொடரவும்',
        'noDistrictProvided': 'மாவட்டம் வழங்கப்படவில்லை.',
        'noCoordsProvided': 'ஆள்கூறுகள் வழங்கப்படவில்லை.',
        'connectionErrorWeather': '{} க்கான வானிலை மீட்டெடுப்பதில் இணைப்பு பிழை. உங்கள் இணைய இணைப்பை சரிபார்க்கவும்.',
        'timeoutErrorWeather': '{} க்கான வானிலை மீட்டெடுப்பதில் காலக்கெடு. தயவுசெய்து மீண்டும் முயற்சிக்கவும்.',
        'connectionErrorWeatherCoords': 'ஆள்கூறுகள் ({}, {}) க்கான வானிலை மீட்டெடுப்பதில் இணைப்பு பிழை. உங்கள் இணைய இணைப்பை சரிபார்க்கவும்.',
        'timeoutErrorWeatherCoords': 'ஆள்கூறுகள் ({}, {}) க்கான வானிலை மீட்டெடுப்பதில் காலக்கெடு. தயவுசெய்து மீண்டும் முயற்சிக்கவும்.',
        'invalidWeatherDataCoords': 'ஆள்கூறுகள் ({}, {}) க்கான தவறான வானிலை தரவு பெறப்பட்டது.',
        'district_Amritsar': 'அமிர்தசரஸ்',
        'district_Barnala': 'பர்னாலா',
        'district_Bathinda': 'பட்டிண்டா',
        'district_Faridkot': 'பரிட்கோட்',
        'district_FatehgarhSahib': 'பதேகர் சாகிப்',
        'district_Fazilka': 'பாசில்கா',
        'district_Ferozepur': 'பெரோஸ்பூர்',
        'district_Gurdaspur': 'குர்தாஸ்பூர்',
        'district_Hoshiarpur': 'ஹோஷியார்பூர்',
        'district_Jalandhar': 'ஜலந்தர்',
        'district_Kapurthala': 'கபூர்தலா',
        'district_Ludhiana': 'லூதியானா',
        'district_Mansa': 'மான்சா',
        'district_Moga': 'மோகா',
        'district_Muktsar': 'முக்த்சர்',
        'district_Pathankot': 'பதான் கோட்',
        'district_Patiala': 'பாட்டியாலா',
        'district_Rupnagar': 'ரூப்நகர்',
        'district_Sangrur': 'சங்கரூர்',
        'district_ShaheedBhagatSinghNagar': 'ஷஹீத் பகத் சிங் நகர்',
        'district_SriMuktsarSahib': 'ஸ்ரீ முக்த்சர் சாகிப்',
        'district_TarnTaran': 'தரன் தாரன்',
        'authenticationFailed': 'அங்கீகாரம் தோல்வியடைந்தது. உங்கள் SMTP பயனர் பெயர் மற்றும் கடவுச்சொல்லை சரிபார்க்கவும்.',
        'couldNotConnectSmtp': 'SMTP சேவையகத்துடன் இணைக்க முடியவில்லை. தயவுசெய்து சேவையக முகவரி மற்றும் போர்ட்டைச் சரிபார்க்கவும்.',
        'smtpError': 'மின்னஞ்சல் அனுப்பும்போது ஒரு SMTP பிழை ஏற்பட்டது.',
        'unexpectedError': 'ஒரு எதிர்பாராத பிழை ஏற்பட்டது:'
    },
    'mr': {
        'welcome': 'जलनीती AI',
        'tagline': 'भूजल स्थितींसाठी तुमचा आभासी सहायक.',
        'getStarted': 'सुरुवात करा',
        'dashboard': 'डॅशबोर्ड',
        'dataExplorer': 'डेटा एक्सप्लोरर',
        'educationalMode': 'शैक्षणिक मोड',
        'logout': 'लॉगआउट',
        'aiChatbot': 'AI चॅटबॉट',
        'groundwaterCharts': 'भूजल चार्ट्स',
        'weather': 'हवामान',
        'in': 'मध्ये',
        'temperature': 'तापमान',
        'feelsLike': 'असे वाटते',
        'minTemp': 'किमान तापमान',
        'maxTemp': 'कमाल तापमान',
        'humidity': 'आर्द्रता',
        'pressure': 'दाब',
        'windSpeed': 'वाऱ्याचा वेग',
        'description': 'वर्णन',
        'couldNotFetchWeather': 'साठी हवामान डेटा मिळवता आला नाही',
        'theSelectedLocation': 'निवडलेले स्थान',
        'districtSelector': 'जिल्हा निवडक',

        'authentication': 'प्रमाणीकरण',
        'enterYourGmail': 'तुमचा Gmail पत्ता प्रविष्ट करा',
        'sendOtp': 'OTP पाठवा',
        'verifyOtp': 'OTP सत्यापित करा',
        'otpSentTo': 'एक OTP पाठवला गेला आहे',
        'enterOtp': 'OTP प्रविष्ट करा',
        'verify': 'सत्यापित करा',
        'dataExplorerForResearchers': 'संशोधकांसाठी डेटा एक्सप्लोरर',
        'dataExplorerWelcome': 'जलनीती AI डेटा एक्सप्लोररमध्ये आपले स्वागत आहे. हा विभाग संशोधक आणि धोरणकर्त्यांसाठी भूजल डेटामध्ये सखोल अभ्यास करण्यासाठी डिझाइन केला आहे.',
        'keyFeatures': 'मुख्य वैशिष्ट्ये:',
        'advancedFilters': 'प्रगत फिल्टर:',
        'advancedFiltersDesc': 'जिल्हा, ब्लॉक, वर्ष, हंगाम आणि विविध भूजल पॅरामीटर्स (उदा. खोली, गुणवत्ता निर्देशक) द्वारे डेटा फिल्टर करा.',
        'dataVisualization': 'डेटा व्हिज्युअलायझेशन:',
        'dataVisualizationDesc': 'भूजल पातळी आणि गुणवत्तेतील ट्रेंड आणि पॅटर्नची कल्पना करण्यासाठी सानुकूल चार्ट आणि ग्राफ तयार करा.',
        'comparativeAnalysis': 'तुलनात्मक विश्लेषण:',
        'comparativeAnalysisDesc': 'विविध जिल्ह्यांमध्ये किंवा कालावधीत भूजल डेटाची तुलना करा.',
        'exportOptions': 'निर्यात पर्याय:',
        'exportOptionsDesc': 'पुढील विश्लेषणासाठी फिल्टर केलेला आणि व्हिज्युअलाइज केलेला डेटा CSV किंवा एक्सेल स्वरूपात निर्यात करा.',
        'sourceData': 'स्रोत डेटा:',
        'sourceDataDesc': 'CGWB (केंद्रीय भूजल मंडळ) आणि इतर संबंधित एजन्सींसारख्या स्त्रोतांकडून कच्च्या डेटावर प्रवेश करा.',
        'notePlaceholder': '(टीप: हे एक प्लेसहोल्डर आहे. वास्तविक डेटा एकत्रीकरण आणि परस्परसंवादी वैशिष्ट्ये भविष्यातील टप्प्यांमध्ये लागू केली जातील.)',
        'educationalModeTitle': 'शैक्षणिक मोड',
        'educationalModeWelcome': 'जलनीती AI शैक्षणिक मोडमध्ये आपले स्वागत आहे. येथे आपण भूजल आणि जलसंधारणाच्या विविध पैलूंबद्दल जाणून घेऊ शकता.',
        'learningModules': 'शिकण्याचे मॉड्यूल्स:',
        'understandingAquifers': 'जलचरांना समजून घेणे:',
        'understandingAquifersDesc': 'जलचर काय आहेत, ते कसे कार्य करतात आणि ते का महत्त्वाचे आहेत?',
        'groundwaterRecharge': 'भूजल पुनर्भरण:',
        'groundwaterRechargeDesc': 'भूजल को फिर से भरने के प्राकृतिक और कृत्रिम तरीकों के बारे में जानें।',
        'waterConservation': 'जलसंधारण तंत्र:',
        'waterConservationDesc': 'शेती आणि दैनंदिन जीवनात पाणी वाचवण्यासाठी व्यावहारिक टिप्स आणि रणनीती शोधा।',
        'groundwaterQuality': 'भूजल गुणवत्ता:',
        'groundwaterQualityDesc': 'पाण्याच्या गुणवत्तेवर परिणाम करणारे घटक आणि आरोग्य आणि पिकांवर त्याचा परिणाम समजून घ्या।',
        'interactiveFeatures': 'परस्परसंवादी वैशिष्ट्ये:',
        'gamifiedQuizzes': 'गेमिफाइड क्विझ:',
        'gamifiedQuizzesDesc': 'मजेदार आणि आकर्षक क्विझसह आपल्या ज्ञानाची चाचणी घ्या।',
        'practicalTips': 'व्यावहारिक टिप्स:',
        'practicalTipsDesc': 'शाश्वत जल व्यवस्थापनावर कार्यवाही करण्यायोग्य सल्ला मिळवा।',
        'caseStudies': 'केस स्टडीज:',
        'caseStudiesDesc': 'यशस्वी भूजल व्यवस्थापनाची वास्तविक-जगातील उदाहरणे एक्सप्लोर करा।',
        'advancedTopics': 'प्रगत विषय',
        'groundwaterModeling': 'भूजल मॉडेलिंग:',
        'groundwaterModelingDesc': 'भूजल प्रणालींचे अनुकरण करण्यासाठी आणि भविष्यातील ट्रेंडचा अंदाज घेण्यासाठी संख्यात्मक मॉडेल कसे वापरावे.',
        'isotopeHydrology': 'आइसोटोप जलविज्ञान:',
        'isotopeHydrologyDesc': 'पाण्याच्या स्त्रोतांचा आणि त्यांच्या चक्रांचा मागोवा घेण्यासाठी स्थिर आणि किरणोत्सर्गी आइसोटोपचा वापर.',
        'managedAquiferRecharge': 'व्यवस्थापित जलचर पुनर्भरण (MAR):',
        'managedAquiferRechargeDesc': 'भूजल संसाधने वाढवण्यासाठी हेतुपुरस्सर भूजल पुनर्भरण तंत्रांचा परिचय.',
        'glossary': 'शब्दसंग्रह',
        'aquiferTerm': 'जलचर:',
        'aquiferTermDesc': 'एक भूमिगत थर ज्यामध्ये जलचर खडक, फ्रॅक्चर खडक किंवा असंघटित सामग्री (खडी, वाळू, गाळ) असते ज्यातून भूजल काढता येते.',
        'waterTableTerm': 'जलस्तर:',
        'waterTableTermDesc': 'ती पृष्ठभाग ज्याखाली माती किंवा खडक भूजलाने संतृप्त असतात.',
        'permeabilityTerm': 'पारगम्यता:',
        'permeabilityTermDesc': 'एखाद्या सामग्रीची क्षमता ज्यातून द्रव पदार्थ जाऊ शकतात.',
        'porosityTerm': 'सच्छिद्रता:',
        'porosityTermDesc': 'एखाद्या खडकात किंवा गाळात असलेल्या छिद्रांचे किंवा रिकाम्या जागांचे प्रमाण.',
        'artesianWellTerm': 'आर्टेशियन विहीर:',
        'artesianWellTermDesc': 'एक विहीर जी एका मर्यादित जलचरात ड्रिल केली जाते जिथे पाणी नैसर्गिकरित्या पृष्ठभागावर दाबाने वाढते.',
        'geolocationDenied': 'भू-स्थान नाकारले किंवा अनुपलब्ध. कृपया एक जिल्हा निवडा.',
        'geolocationNotSupported': 'या ब्राउझरमध्ये भू-स्थान समर्थित नाही.',
        'invalidOtp': 'अवैध ओटीपी. कृपया पुन्हा प्रयत्न करा.',
        'errorFetchingWeather': '{} साठी हवामान डेटा मिळवता आला नाही. कृपया नंतर पुन्हा प्रयत्न करा.',
        'invalidWeatherData': '{} साठी अवैध हवामान डेटा प्राप्त झाला.',
        'unexpectedWeatherError': '{} साठी एक अनपेक्षित त्रुटी आली.',
        'noMessageProvided': 'कोणताही संदेश प्रदान केला नाही',
        'invalidChatbotResponse': 'चॅटबॉटकडून वैध प्रतिसाद मिळू शकला नाही. कृपया नंतर पुन्हा प्रयत्न करा.',
        'errorCommunicatingWithGemini': 'जेमिनी एआय एपीआयशी संवाद साधताना त्रुटी: {}',
        'unexpectedChatbotError': 'चॅटबॉटमध्ये एक अनपेक्षित त्रुटी आली.',
        'errorListingGeminiModels': 'जेमिनी मॉडेल्सची यादी करताना त्रुटी: {}',
        'errorGettingGeolocation': 'भू-स्थान मिळवताना त्रुटी:',
        'errorFetchingWeatherDataByDistrict': 'जिल्ह्यानुसार हवामान डेटा मिळवताना त्रुटी:',
        'errorFetchingWeatherDataByCoords': 'निर्देशांकानुसार हवामान डेटा मिळवताना त्रुटी:',
        'errorDecodingJsonWeather': '{} साठी हवामान डेटासाठी JSON डीकोड करताना त्रुटी:',
        'errorDecodingJsonWeatherCoords': 'निर्देशांक ({}, {}) साठी हवामान डेटासाठी JSON डीकोड करताना त्रुटी:',
        'errorFetchingWeatherCoords': 'निर्देशांक ({}, {}) साठी हवामान डेटा मिळवताना त्रुटी:',
        'unexpectedErrorWeatherCoords': 'निर्देशांक ({}, {}) साठी हवामान मिळवताना एक अनपेक्षित त्रुटी आली:',
        'errorFetchingBotResponse': 'बॉट प्रतिसाद मिळवताना त्रुटी:',
        'sorryTroubleConnectingAI': 'माफ करा, मला एआयशी कनेक्ट करण्यात समस्या येत आहे.',
        'you': 'तुम्ही',
        'bot': 'बॉट',
        'error': 'त्रुटी',
        'currentLocation': 'वर्तमान स्थान',
        'errorCommunicatingWithAI': 'एआयशी संवाद साधताना त्रुटी: {}',
        'guest_login_button': 'अतिथी म्हणून सुरू ठेवा',
        'noDistrictProvided': 'कोणताही जिल्हा प्रदान केला नाही.',
        'noCoordsProvided': 'कोणतेही निर्देशांक प्रदान केले नाहीत.',
        'connectionErrorWeather': '{} साठी हवामान मिळवताना कनेक्शन त्रुटी. कृपया आपले इंटरनेट कनेक्शन तपासा.',
        'timeoutErrorWeather': '{} साठी हवामान मिळवताना वेळ संपली. कृपया पुन्हा प्रयत्न करा.',
        'connectionErrorWeatherCoords': 'निर्देशांक ({}, {}) साठी हवामान मिळवताना कनेक्शन त्रुटी. कृपया आपले इंटरनेट कनेक्शन तपासा.',
        'timeoutErrorWeatherCoords': 'निर्देशांक ({}, {}) साठी हवामान मिळवताना वेळ संपली. कृपया पुन्हा प्रयत्न करा.',
        'invalidWeatherDataCoords': 'निर्देशांक ({}, {}) साठी अवैध हवामान डेटा प्राप्त झाला.',
        'district_Amritsar': 'अमृतसर',
        'district_Barnala': 'बरनाला',
        'district_Bathinda': 'बठिंडा',
        'district_Faridkot': 'फरीदकोट',
        'district_FatehgarhSahib': 'फतेहगड साहिब',
        'district_Fazilka': 'फाजिल्का',
        'district_Ferozepur': 'फिरोजपूर',
        'district_Gurdaspur': 'गुरदासपूर',
        'district_Hoshiarpur': 'होशियारपूर',
        'district_Jalandhar': 'जालंधर',
        'district_Kapurthala': 'कपूरथला',
        'district_Ludhiana': 'लुधियाना',
        'district_Mansa': 'मानसा',
        'district_Moga': 'मोगा',
        'district_Muktsar': 'मुक्तसर',
        'district_Pathankot': 'पठाणकोट',
        'district_Patiala': 'पटियाला',
        'district_Rupnagar': 'रूपनगर',
        'district_Sangrur': 'संगरूर',
        'district_ShaheedBhagatSinghNagar': 'शहीद भगत सिंह नगर',
        'district_SriMuktsarSahib': 'श्री मुक्तसर साहिब',
        'district_TarnTaran': 'तरन तारन',
        'authenticationFailed': 'प्रमाणीकरण अयशस्वी. कृपया आपले SMTP वापरकर्तानाव आणि संकेतशब्द तपासा.',
        'couldNotConnectSmtp': 'SMTP सर्व्हरशी कनेक्ट होऊ शकलो नाही. कृपया सर्व्हर पत्ता आणि पोर्ट तपासा.',
        'smtpError': 'ईमेल पाठवताना SMTP त्रुटी आली.',
        'unexpectedError': 'एक अनपेक्षित त्रुटी आली:'
    }
    }


@app.before_request
def set_language():
    session_language = session.get('language', 'en')
    g.locale = session_language

@app.route('/set_language', methods=['POST'])
def set_language_route():
    language = request.json.get('language') 
    if language in TRANSLATIONS:
        session['language'] = language
        return jsonify({'status': 'success', 'language': language})
    return jsonify({'status': 'error', 'message': 'Invalid language'}), 400


def _(text_key):
    lang = g.locale
    return TRANSLATIONS.get(lang, {}).get(text_key, text_key)


app.jinja_env.globals['_'] = _


SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SMTP_USERNAME = os.environ.get("SMTP_USERNAME", "jalniti.ai66@gmail.com")  
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "YOUR_SMTP_PASSWORD_HERE")      

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guest_login')
def guest_login():
    session['guest'] = True
    return redirect(url_for('dashboard'))

@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        email = request.form['email']
        otp = str(random.randint(100000, 999999))
        session['otp'] = otp
        session['email'] = email

        try:
            msg = MIMEText(f'Your OTP for JALNITI AI is: {otp}')
            msg['Subject'] = 'JALNITI AI - OTP Verification'
            msg['From'] = SMTP_USERNAME
            msg['To'] = email

            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(SMTP_USERNAME, SMTP_PASSWORD)
                server.sendmail(SMTP_USERNAME, [email], msg.as_string())
            
            return redirect(url_for('verify'))
        except smtplib.SMTPAuthenticationError as e:
            print(f"SMTP Authentication Error: {e}")
            return _("authenticationFailed")
        except smtplib.SMTPConnectError as e:
            print(f"SMTP Connection Error: {e}")
            return _("couldNotConnectSmtp")
        except smtplib.SMTPException as e:
            print(f"SMTP Error: {e}")
            return _("smtpError")
        except Exception as e:
            print(f"An unexpected error occurred during email sending: {e}")
            return f'{_("unexpectedError")} {e}'

    return render_template('auth.html')

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if 'email' not in session:
        return redirect(url_for('auth'))

    if request.method == 'POST':
        user_otp = request.form['otp']
        if 'otp' in session and user_otp == session['otp']:
            session.pop('otp', None)
            return redirect(url_for('dashboard'))
        else:
            return _("invalidOtp")

    return render_template('verify.html')

@app.route('/dashboard')
def dashboard():
    if 'email' in session or 'guest' in session:
        return render_template('dashboard.html')
    return redirect(url_for('auth'))

@app.route('/data_explorer')
def data_explorer():
    if 'email' in session or 'guest' in session:
        return render_template('data_explorer.html')
    return redirect(url_for('auth'))

@app.route('/educational_mode')
def educational_mode():
    if 'email' in session or 'guest' in session:
        return render_template('educational_mode.html')
    return redirect(url_for('auth'))

@app.route('/rainfall_data')
def rainfall_data():
    # Mock data for average rainfall in the last 3 days for Punjab districts
    # In a real application, this would fetch data from a weather API
    # that supports historical data (e.g., WeatherAPI.com, AccuWeather, etc.)
    # OpenWeatherMap free tier does NOT provide historical data.
    punjab_districts = [
        'Amritsar', 'Barnala', 'Bathinda', 'Faridkot', 'Fatehgarh Sahib',
        'Fazilka', 'Ferozepur', 'Gurdaspur', 'Hoshiarpur', 'Jalandhar',
        'Kapurthala', 'Ludhiana', 'Mansa', 'Moga', 'Muktsar', 'Pathankot',
        'Patiala', 'Rupnagar', 'Sangrur', 'Shaheed Bhagat Singh Nagar',
        'Sri Muktsar Sahib', 'Tarn Taran'
    ]
    
    # Generate random rainfall data for demonstration
    rainfall_values = [round(random.uniform(0.5, 20.0), 2) for _ in punjab_districts]

    data = {
        'labels': punjab_districts,
        'values': rainfall_values
    }
    return jsonify(data)

@app.route('/weather')
def get_weather_by_district():
    district = request.args.get('district')
    if not district:
        return jsonify({'error': _('noDistrictProvided')}), 400

    # OpenWeatherMap API does not directly support district names for all locations.
    # It's better to use city names or coordinates.
    # For Punjab districts, we'll try to use the district name as city name.
    # A more robust solution would involve a mapping of districts to city names/coordinates.
    params = {
        'q': f"{district}, IN", # Assuming India
        'appid': OPENWEATHER_API_KEY,
        'units': 'metric' # For Celsius
    }
    try:
        response = requests.get(OPENWEATHER_BASE_URL, params=params)
        response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)
        weather_data = response.json()

        # Extract only current weather data
        current_weather = {
            'temp_c': weather_data['main']['temp'],
            'feelslike_c': weather_data['main']['feels_like'],
            'humidity': weather_data['main']['humidity'],
            'wind_kph': weather_data['wind']['speed'] * 3.6, # Convert m/s to kph
            'condition_text': weather_data['weather'][0]['description'].capitalize()
        }
        return jsonify({'current': current_weather, 'location': {'name': district}})

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error fetching weather for {district}: {e.response.status_code} - {e.response.text}")
        return jsonify({'error': _('errorFetchingWeather').format(district)}), e.response.status_code
    except requests.exceptions.ConnectionError as e:
        print(f"Connection Error fetching weather for {district}: {e}")
        return jsonify({'error': _('connectionErrorWeather').format(district)}), 500
    except requests.exceptions.Timeout as e:
        print(f"Timeout Error fetching weather for {district}: {e}")
        return jsonify({'error': _('timeoutErrorWeather').format(district)}), 500
    except requests.exceptions.RequestException as e:
        print(f"Request Error fetching weather for {district}: {e}")
        return jsonify({'error': _('unexpectedWeatherError').format(district)}), 500
    except KeyError as e:
        print(f"KeyError in weather data for {district}: {e} - Full response: {weather_data}")
        return jsonify({'error': _('invalidWeatherData').format(district)}), 500
    except Exception as e:
        print(f"An unexpected error occurred fetching weather for {district}: {e}")
        return jsonify({'error': _('unexpectedWeatherError').format(district)}), 500

@app.route('/weather_by_coords')
def get_weather_by_coords():
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    if not lat or not lon:
        return jsonify({'error': _('noCoordsProvided')}), 400

    params = {
        'lat': lat,
        'lon': lon,
        'appid': OPENWEATHER_API_KEY,
        'units': 'metric' # For Celsius
    }
    try:
        response = requests.get(OPENWEATHER_BASE_URL, params=params)
        response.raise_for_status()
        weather_data = response.json()

        current_weather = {
            'temp_c': weather_data['main']['temp'],
            'feelslike_c': weather_data['main']['feels_like'],
            'humidity': weather_data['main']['humidity'],
            'wind_kph': weather_data['wind']['speed'] * 3.6, # Convert m/s to kph
            'condition_text': weather_data['weather'][0]['description'].capitalize()
        }
        location_name = weather_data['name'] # City name from API response
        return jsonify({'current': current_weather, 'location': {'name': location_name}})

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error fetching weather for coords ({lat}, {lon}): {e.response.status_code} - {e.response.text}")
        return jsonify({'error': _('errorFetchingWeatherCoords').format(lat, lon)}), e.response.status_code
    except requests.exceptions.ConnectionError as e:
        print(f"Connection Error fetching weather for coords ({lat}, {lon}): {e}")
        return jsonify({'error': _('connectionErrorWeatherCoords').format(lat, lon)}), 500
    except requests.exceptions.Timeout as e:
        print(f"Timeout Error fetching weather for coords ({lat}, {lon}): {e}")
        return jsonify({'error': _('timeoutErrorWeatherCoords').format(lat, lon)}), 500
    except requests.exceptions.RequestException as e:
        print(f"Request Error fetching weather for coords ({lat}, {lon}): {e}")
        return jsonify({'error': _('unexpectedErrorWeatherCoords').format(lat, lon)}), 500
    except KeyError as e:
        print(f"KeyError in weather data for coords ({lat}, {lon}): {e} - Full response: {weather_data}")
        return jsonify({'error': _('invalidWeatherDataCoords').format(lat, lon)}), 500
    except Exception as e:
        print(f"An unexpected error occurred fetching weather for coords ({lat}, {lon}): {e}")
        return jsonify({'error': _('unexpectedErrorWeatherCoords').format(lat, lon)}), 500

@app.route('/chatbot_response', methods=['POST'])
def chatbot_response():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'error': _('noMessageProvided')}), 400

    try:
        response_text = local_chatbot.generate_response(user_message)
        return jsonify({'response': response_text})
    except Exception as e:
        print(f"Error communicating with local AI: {e}")
        return jsonify({'error': _('errorCommunicatingWithAI').format(str(e))}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001, use_reloader=False)

