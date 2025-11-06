import sys;
# import random;
import secrets;
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton, QLabel, QLineEdit,
    QSpinBox, QVBoxLayout, QHBoxLayout, QGridLayout
);
from PyQt6.QtCore import Qt, QTimer, QPoint;
from PyQt6.QtGui import QPixmap, QPainter, QColor, QBrush;

class randomWalkWindow(QMainWindow):
    def __init__(self):
        super().__init__();
        self.setWindowTitle('drunkard\'s walk');
        self.setFixedSize(1024, 760);

        self.stepCounts = [0, 0, 0, 0];
        self.currentPos = QPoint(350, 350);
        self.prevPos = QPoint(0, 0);
        self.totalStepsGoal = 0;
        self.stepsDone = 0;
        # self.rng = random.Random();
        self.rng = secrets;
        self.drunkardColor = '#FF60AF';
        self.pathColor = '#6C6C6C';

        central = QWidget();
        self.setCentralWidget(central);
        layout = QHBoxLayout();
        central.setLayout(layout);

        self.canvasLabel = QLabel();
        self.canvasSize = 700;
        pix = QPixmap(self.canvasSize, self.canvasSize);
        pix.fill(Qt.GlobalColor.white);
        self.pixmap = pix;
        self.canvasLabel.setPixmap(self.pixmap);
        self.canvasLabel.setFixedSize(self.canvasSize, self.canvasSize);
        layout.addWidget(self.canvasLabel);

        ctrl = QWidget();
        ctrlLayout = QVBoxLayout();
        ctrl.setLayout(ctrlLayout);
        layout.addWidget(ctrl);

        grid = QGridLayout();
        ctrlLayout.addLayout(grid);

        grid.addWidget(QLabel('Steps:'), 0, 0);
        self.spinSteps = QSpinBox();
        self.spinSteps.setRange(1, 999999);
        self.spinSteps.setValue(5000);
        grid.addWidget(self.spinSteps, 0, 1);

        grid.addWidget(QLabel('Interval (ms):'), 1, 0);
        self.spinInterval = QSpinBox();
        self.spinInterval.setRange(1, 9999);
        self.spinInterval.setValue(1);
        grid.addWidget(self.spinInterval, 1, 1);

        self.btnStart = QPushButton('Start');
        self.btnStart.clicked.connect(self.onStartClicked);
        ctrlLayout.addWidget(self.btnStart);

        ctrlLayout.addSpacing(10);
        self.txtUp = QLineEdit(); 
        self.txtUp.setReadOnly(True);
        self.txtDown = QLineEdit(); 
        self.txtDown.setReadOnly(True);
        self.txtLeft = QLineEdit(); 
        self.txtLeft.setReadOnly(True);
        self.txtRight = QLineEdit(); 
        self.txtRight.setReadOnly(True);

        grid.addWidget(QLabel('Up:'), 2, 0); 
        grid.addWidget(self.txtUp, 2, 1);
        grid.addWidget(QLabel('Down:'), 3, 0); 
        grid.addWidget(self.txtDown, 3, 1);
        grid.addWidget(QLabel('Left:'), 4, 0); 
        grid.addWidget(self.txtLeft, 4, 1);
        grid.addWidget(QLabel('Right:'), 5, 0); 
        grid.addWidget(self.txtRight, 5, 1);

        self.timer = QTimer(self);
        self.timer.timeout.connect(self.onTimerTick);

        ctrlLayout.addStretch(1);

    def onStartClicked(self):
        self.stepCounts = [0, 0, 0, 0];
        self.currentPos = QPoint(350, 350);
        self.prevPos = QPoint(self.currentPos);
        self.totalStepsGoal = int(self.spinSteps.value());
        self.stepsDone = 0;

        self.pixmap.fill(Qt.GlobalColor.white);
        p = QPainter(self.pixmap);
        p.setBrush(QBrush(QColor(self.drunkardColor)));
        p.setPen(Qt.PenStyle.NoPen);
        p.drawEllipse(self.currentPos, 2, 2);
        p.end();
        self.canvasLabel.setPixmap(self.pixmap);

        self.timer.start(int(self.spinInterval.value()));
        self.btnStart.setEnabled(False);
        self.updateTextboxes();

    def onTimerTick(self):
        self.prevPos = QPoint(self.currentPos);
        self.stepsDone += 1;

        # direction = self.rng.randint(0, 3);
        direction = self.rng.randbelow(4);
        if (direction == 0):
            self.currentPos.setY(self.currentPos.y() - 5);
            self.stepCounts[0] += 1;
        elif (direction == 1):
            self.currentPos.setY(self.currentPos.y() + 5);
            self.stepCounts[1] += 1;
        elif (direction == 2):
            self.currentPos.setX(self.currentPos.x() - 5);
            self.stepCounts[2] += 1;
        else:
            self.currentPos.setX(self.currentPos.x() + 5);
            self.stepCounts[3] += 1;

        x = max(0, min(self.currentPos.x(), self.canvasSize - 1));
        y = max(0, min(self.currentPos.y(), self.canvasSize - 1));
        self.currentPos = QPoint(x, y);

        p = QPainter(self.pixmap);
        p.setBrush(QBrush(QColor(self.pathColor)));
        p.setPen(Qt.PenStyle.NoPen);
        p.drawEllipse(self.prevPos, 2, 2);
        p.setBrush(QBrush(QColor(self.drunkardColor)));
        p.drawEllipse(self.currentPos, 2, 2);
        p.end();
        self.canvasLabel.setPixmap(self.pixmap);

        if (self.stepsDone >= self.totalStepsGoal):
            total = float(self.totalStepsGoal);
            self.txtUp.setText(f'{self.stepCounts[0]} {(self.stepCounts[0] / total) * 100:.2f}%');
            self.txtDown.setText(f'{self.stepCounts[1]} {(self.stepCounts[1] / total) * 100:.2f}%');
            self.txtLeft.setText(f'{self.stepCounts[2]} {(self.stepCounts[2] / total) * 100:.2f}%');
            self.txtRight.setText(f'{self.stepCounts[3]} {(self.stepCounts[3] / total) * 100:.2f}%');
            self.timer.stop();
            self.btnStart.setEnabled(True);
        else:
            self.updateTextboxes();

    def updateTextboxes(self):
        total = self.stepCounts[0] + self.stepCounts[1] + self.stepCounts[2] + self.stepCounts[3] + 4.0;
        # self.txtUp.setText(str(self.stepCounts[0]));
        # self.txtDown.setText(str(self.stepCounts[1]));
        # self.txtLeft.setText(str(self.stepCounts[2]));
        # self.txtRight.setText(str(self.stepCounts[3]));
        self.txtUp.setText(f'{self.stepCounts[0]} {(self.stepCounts[0] / total) * 100:.2f}%');
        self.txtDown.setText(f'{self.stepCounts[1]} {(self.stepCounts[1] / total) * 100:.2f}%');
        self.txtLeft.setText(f'{self.stepCounts[2]} {(self.stepCounts[2] / total) * 100:.2f}%');
        self.txtRight.setText(f'{self.stepCounts[3]} {(self.stepCounts[3] / total) * 100:.2f}%');

def main():
    app = QApplication(sys.argv);
    w = randomWalkWindow();
    w.show();
    sys.exit(app.exec());

if __name__ == '__main__':
    main();
