try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore,	QtGui, QtWidgets
	from shiboken2 import wrapInstance

import maya.OpenMayaUI as omui
import os

ROOT_RESOURCE_DIR = 'C:/Users/ICT68/Documents/maya/2025/scripts/MyStyleTool'

class MyStyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('My Tool')
		self.resize(300,100)

		self.mainLayot = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayot)
		self.setStyleSheet('background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #D2C1B6, stop:1 #2b619e);')

		#image 
		self.imageLabel =QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/png/conan.jpg")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(300,300),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		)
		self.imageLabel.setPixmap(scaled_pixmap)
		#self.imageLabel.setPixmap(self.imagePixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
		self.mainLayot.addWidget(self.imageLabel)

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayot.addLayout(self.nameLayout)

		#self.nameIconLabel = QtWidgetsQLabel()
		#self.nameIconPixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/png/penguin.png")
		self.nameLabel = QtWidgets.QLabel('👻 Name :')

		self.nameLabel.setStyleSheet(
			'''
				QLabel{
					color: white;
					background-color: #3C467B;
					border-radius: 8px;
					padding: 8px;
					font-family: Papyrus;
					font-size: 16px;
					font-weight: bold;
				}
			'''
		)
		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			'''
				QLineEdit {
					color: navy;
					background-color: #3C467B;
					border-radius: 8px;
					padding: 8px;
					font-family: Papyrus;
					font-size: 16px;
					font-weight: bold;
				}
			'''
		)
		self.nameLayout.addWidget(self.nameLabel)	
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayot.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('Create ❤️')
		self.createButton.setStyleSheet(
			'''
				QPushButton {
				background-color: #3DFF3D;
				color: black;
				border-radius: 10px;
				padding: 8px;
				font-family: Papyrus;
				font-size: 16px;
				font-weight: bold;
				}
				QPushButton:hover {
					background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed {
					background-color: navy;
				}
			'''
			)
		self.cancelButton = QtWidgets.QPushButton('Cancel 😒')
		self.cancelButton.clicked.connect(self.close)
		self.cancelButton.setStyleSheet(
			'''
				QPushButton {
				background-color: #FF1A14;
				color: white;
				border-radius: 10px;
				padding: 8px;
				font-family: Papyrus;
				font-size: 16px;
				font-weight: bold;
				}
				QPushButton:hover {
					background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed {
					background-color: navy;
				}
			'''
			)
		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayot.addStretch()

def run():
	global ui

	try:
		ui.close()
	except:
		pass
	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui = MyStyleToolDialog(parent=ptr)
	ui.show()