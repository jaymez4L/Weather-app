##########--------------------------------------------------------------------------------------------------
# WEATHER APPLICATION USING PYQT5

import sys
import os
import requests
from PyQt5.QtWidgets import (QWidget, QApplication, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import  Qt



class WeatherAPP(QWidget): 
  def __init__(self):
    super().__init__()
    self.city_label = QLabel("Enter city name: ", self)
    self.city_input = QLineEdit(self)
    self.get_weather_button = QPushButton("Get Weather", self)
    self.temparature_label = QLabel(self)  #ADD THE DEGREE SIGN
    self.emoji_label = QLabel(self)     
    self.description_label = QLabel(self)
    self.initUI()

  def initUI(self):
    self.setWindowTitle("Weather App")

    vbox = QVBoxLayout()

    vbox.addWidget(self.city_label)
    vbox.addWidget(self.city_input)
    vbox.addWidget(self.get_weather_button)
    vbox.addWidget(self.temparature_label)
    vbox.addWidget(self.emoji_label)
    vbox.addWidget(self.description_label)
    self.setLayout(vbox)

    self.city_label.setAlignment(Qt.AlignCenter)
    self.city_input.setAlignment(Qt.AlignCenter)
    self.temparature_label.setAlignment(Qt.AlignCenter)
    self.emoji_label.setAlignment(Qt.AlignCenter)
    self.description_label.setAlignment(Qt.AlignCenter)


    self.city_label.setObjectName("city_label")
    self.city_input.setObjectName("city_input")   
    self.temparature_label.setObjectName("temparature_label")
    self.emoji_label.setObjectName("emoji_label")
    self.get_weather_button.setObjectName("get_weather_button")
    self.description_label.setObjectName("description_label")


    self.setStyleSheet("""
        QLabel, QPushButton{
            font-family : calibri; 
        }

        QLabel#city_label{
            font-size : 40px; 
            font-style : italic; 
            font-weight : bold;
        }


        QLineEdit#city_input{
          font-size : 40px; 
        }


        QPushButton#get_weather_button{
          font-size : 30px;
          font-weight : bold;
        }

        QLabel#temparature_label{
          font-size : 75px;
        }

        QLabel#emoji_label{
          font-size : 70px; 
          font-family: Segoe UI emoji;
        }

        QLabel#description_label{
          font-size : 50px;
        }




    """)

    self.get_weather_button.clicked.connect(self.get_weather)
    self.city_input.returnPressed.connect(self.get_weather_button.click) # Added this line to allow pressing Enter to trigger the button click event

  def get_weather(self): 
    api_key = "431604674848a126370b5953538670df"
    city = self.city_input.text()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

    try: 
        response = requests.get(url)
        response.raise_for_status()  # This will raise an HTTPError for bad responses (4xx and 5xx)
        data = response.json()

        if data["cod"] == 200: 
          self.display_weather(data)

    except requests.exceptions.HTTPError as http_error:
          match response.status_code :
            case 400:
              self.display_error("Bad request:\nPlease check your input")
            case 401:
              self.display_error("Unauthorized:\nInvalid API key or token")
            case 403:
              self.display_error("Forbidden:\nAccess is Denied")
            case 404:
              self.display_error("City not found:\nCheck the spelling and try again.")
            case 500:
              self.display_error("Internal Server Error:\nPlease try again later")
            case 502:
              self.display_error("Bad Gateway:\nInvalid Request from Server")
            case 503:
              self.display_error("Service Unavailable:\nServer is down")
            case 504:
              self.display_error("Gateway Timeout:\nNo response from the server")
            case _: 
                  self.display_error(f"HTTP Error occurred:\n{http_error}")
              # wildcards eg "_" can be used to catch any other status codes that are not explicitly handled in the match-case statement
        
    except requests.exceptions.ConnectionError: #This will catch any connection-related exceptions, such as DNS failures, refused connections, etc.
        self.display_error("Connection error:\nCheck your internet connection.")
    
    except requests.exceptions.Timeout: #This will catch any timeout-related exceptions, such as when the server takes too long to respond
      self.display_error("Request timed out:\n Please try again.")
    
    except requests.exceptions.TooManyRedirects: #This will catch any exceptions related to too many redirects, such as when the server keeps redirecting the request indefinitely
      self.display_error("Too many redirects:\nCheck the url")

    except requests.exceptions.RequestException as req_error:
      self.display_error(f"Request Error:\n{req_error}")
      

    
  def display_error(self, message): 
      self.temparature_label.setStyleSheet("font-size: 25px;")
      self.temparature_label.setText(message)
      self.emoji_label.clear()
      self.description_label.clear()

  
  def display_weather(self, data):
      temp_k = data["main"]["temp"] # In Kelvin
      #print(temp_k)
      temp_c = temp_k - 273.15 # Convert to Celsius
      temp_f = (temp_k * 9/5) - 459.67 # Convert to Fahrenheit
      #print(temp_c)
      #print(temp_f)
      weather_id = data["weather"][0]["id"] 
      weather_description = data["weather"][0]["description"]

      self.temparature_label.setText(f"{temp_c:.0f}°C")
      self.emoji_label.setText(self.get_weather_emoji(weather_id))
      self.description_label.setText(weather_description.capitalize())

  
   # Remember that static method does not depend on the instance of the class, so we can make it a static method
  @staticmethod
  def get_weather_emoji(weather_id):
    if 200 <= weather_id <= 232:
        return "⛈️"  # Thunderstorm
    elif 300 <= weather_id <= 321:
        return "🌧️"  # Drizzle
    elif 500 <= weather_id <= 501:
      return "🌦️"  # Light Rain
    elif 502 <= weather_id <= 504:
      return "⛈️"  # Heavy Rain
    elif 600 <= weather_id <= 622:
      return "❄️"  # Snow
    elif 701 <= weather_id <= 741:
      return "🌫️"  # Mist/fog
    elif 762 == weather_id:
      return "🌋"  # Volcanic 
    elif 800 == weather_id:
      return "🌤️"  # Clear Sky
    elif 801 <= weather_id <= 804:
      return "☁️"  # Clouds
    else:
      return ""  



    



if __name__ == "__main__":
  app = QApplication(sys.argv)
  weather_app = WeatherAPP()
  weather_app.show()
  sys.exit(app.exec_())