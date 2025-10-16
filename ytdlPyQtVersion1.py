import os
import sys
import subprocess
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from subprocess import PIPE, getoutput, run


def extract_media(file_type, youTubeURL):
    if(file_type == "mp4"):
        print("processing video")
        downloadCommand = "yt-dlp -S ext:mp4:m4a " + youTubeURL
        print("Command: " + downloadCommand)
        subprocess.run(downloadCommand, shell=True, capture_output=True, text=True)
        someFileType = getoutput("yt-dlp -S ext:mp4:m4a --get-filename "+ youTubeURL)
        # someFileType = subprocess.getoutput(' ' + youTubeURL + " -S res,ext:mp4:m4a --recode mp4")
        someFileType = os.getcwd() + "/" + someFileType
        print("File name & path " + someFileType)
        return someFileType
    elif(file_type == "mp3"):
        print("processing audio")
        downloadCommand = 'yt-dlp -x --audio-format mp3 ' + youTubeURL
        print("Command: " + downloadCommand)
        subprocess.run(downloadCommand, shell=True, capture_output=True, text=True)
        someFileType = getoutput("yt-dlp -x --audio-format mp3 --get-filename " + youTubeURL)
        someFileType = os.getcwd() + "/" + someFileType
        print("File name & path: " + someFileType)
        return someFileType
    else:
        print("This shouldn't be possible")
        return -1

def extract_playlist(file_type, youTubeURL):
    if(file_type == "mp4"):
        print("processing video playlist")
        playlistCommand = ["yt-dlp", "-S", "ext:mp4:m4a ", youTubeURL]
        subprocess.call(playlistCommand)
    elif(file_type == "mp3"):
        print("processing audio playlist")
        playlistCommand = ["yt-dlp", "-x", "--audio-format mp3 ", youTubeURL]
        subprocess.call(playlistCommand)
    else:
        print("This shouldn't be possible")
        return -1

def process_media(input_name, output_name, start_time, end_time, file_type):
    print("splitting with these params: " + input_name, output_name, start_time, end_time, file_type)
    if ".mp3" not in output_name and ".mp4" not in output_name:
        print("no output file path specified, using default: " + file_type)
        output_name = output_name[:output_name.rfind(".")]
        output_name += '.' + file_type
    if ".mp3" not in input_name and ".mp4" not in input_name:
        print("no output file path specified, using default: " + file_type)
        input_name = input_name[:input_name.rfind(".")]
        input_name += '.' + file_type
    preparedSplitString = ""
    preparedSplitString ="ffmpeg -ss " + start_time + " -to " + end_time + " -i \"" + input_name + "\" -c copy \"" + output_name + "\""
    print("preprocessed command: " + preparedSplitString)

    
    index = preparedSplitString.rfind(".")
    tempPreparedSplitString = preparedSplitString[:index] + '-cut' + preparedSplitString[index:]
    preparedSplitString = tempPreparedSplitString
    return os.system(preparedSplitString)


def download_media(lineEdits, formatDropdown):
    file_type = ""
    file_name = ""
    youTubeURL = ""
    output_name = ""
    start_time = ""
    end_time = ""
    print("Downloading????")
    print(lineEdits)

    if lineEdits and (len(lineEdits[0].text()) > 0):
        youTubeURL = lineEdits[0].text()
    if formatDropdown.currentText() == 'Audio - MP3':
        file_type = 'mp3'
    elif formatDropdown.currentText() == 'Video - MP4':
        file_type = 'mp4'
    else:
        return
    if lineEdits[4].text():
        extract_playlist(file_type, lineEdits[4].text())
    else:
        file_name = extract_media(file_type, youTubeURL)
    output_name = lineEdits[1].text() if lineEdits[1].text() else file_name
    start_time = lineEdits[2].text()
    end_time = lineEdits[3].text()
    print("The data", file_name, output_name, start_time, end_time, file_type)
    if (output_name and start_time and end_time):
        print("Splitting media")
        print("The data", file_name, output_name, start_time, end_time, file_type)
        process_media(file_name, output_name, start_time, end_time, file_type)

def set_up_Qt():
    print("setting up window")
    app = QApplication([])
    window = QWidget()
    window.setWindowTitle("PyQt App")
    window.setGeometry(100, 100, 1000, 100)
    dialogLayout = QVBoxLayout()
    formLayout = QFormLayout()

    lineEdits = []
    for x in range(5):
        lineEdit = QLineEdit()
        lineEdit.setMaxLength(120)
        lineEdits.append(lineEdit)
    formatDropdown = QComboBox()
    formatDropdown.addItem("Audio - MP3")
    formatDropdown.addItem("Video - MP4")

    formLayout.addRow("Video URL:", lineEdits[0])
    formLayout.addWidget(formatDropdown)
    formLayout.addRow("Output file name (don\'t need file extension/can leave blank):", lineEdits[1])
    formLayout.addRow("Start time (format 00:00:00):", lineEdits[2])
    formLayout.addRow("End time (format 00:00:00):", lineEdits[3])
    formLayout.addRow("Playlist (overrides all other options):", lineEdits[4])
    dlButton = QPushButton()
    dlButton.setText("Download")
    quitButton = QPushButton()
    quitButton.setText("Quit")
    dialogLayout.addLayout(formLayout)
    dialogLayout.addWidget(dlButton)
    dialogLayout.addWidget(quitButton)
    window.setLayout(dialogLayout)
    window.show()

    dlButton.clicked.connect(lambda: download_media(lineEdits, formatDropdown))
    quitButton.clicked.connect(lambda: quitNow())
    sys.exit(app.exec())
    

def quitNow():
    sys.exit()

set_up_Qt()


