try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui,QtWidgets
	from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'C:/Users/User/Documents/maya/2024/scripts/myStyleTool/resource'

class myStyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('teto word of the day')
		self.resize(300,300)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet('background-color: #13EDCC;')

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/image/teto.jpg")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(160,160),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		)
		self.imageLabel.setPixmap(scaled_pixmap)
		self.mainLayout.addWidget(self.imageLabel)

		self.nameLayout = QtWidgets.QVBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.nameLabel= QtWidgets.QLabel('Name :')
		self.nameLabel.setStyleSheet('QLabel{color: black; font-family: Papyrus; font-weight: bold;}')
		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			'''
			QLineEdit{
				background-color: white;
				color: black;
				}
			''')
		self.nameLayout.addWidget(self.nameLabel)
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('Create')
		self.createButton.setStyleSheet(
			'''
				QPushButton {
					background-color: green;
					color: white;
					border-radius: 10px;
					font-size: 16px;
					padding: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
				QPushButton:hover{
					background-color: qlineargradient(x:1, y:1, X2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed{
				background-color: navy;
				}
			''')
		self.cancelButton = QtWidgets.QPushButton('Cancle')
		self.cancelButton.setStyleSheet(
			'''
				QPushButton {
					background-color: red;
					color: white;
					border-radius: 10px;
					font-size: 16px;
					padding: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
				QPushButton:hover{
					background-color: qlineargradient(x:1, y:1, X2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed{
				background-color: navy;
				}
			''')
		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch()

def run():
	global ui
	try:
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()),QtWidgets.QWidget)
	ui = myStyleToolDialog(parent=ptr)
	ui.show()
