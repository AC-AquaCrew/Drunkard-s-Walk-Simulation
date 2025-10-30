using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace WindowsFormsApp1
{
    public partial class Form1 : Form
    {
        public Form1()
        {
            InitializeComponent();
        }
        Graphics G;
        Random R = new Random();    
        double[] XY;
        Point U = new Point(350,350);
        Point Weeeeeee = new Point(0,0);
        int O = 0;
        int J = 0;
        private void Form1_Load(object sender, EventArgs e)
        {
            
        }

        private void button1_Click(object sender, EventArgs e)
        {
            XY = new double[] { 0, 0, 0, 0 };
            U = new Point(350, 350);
            O = int.Parse(numericUpDown1.Value.ToString());

            textBox1.Text = XY[0].ToString();
            textBox2.Text = XY[1].ToString();
            textBox3.Text = XY[2].ToString();
            textBox4.Text = XY[3].ToString(); 

            G = pictureBox1.CreateGraphics();
            G.FillRectangle(new SolidBrush(Color.White), 0, 0, 700, 700);
            G.FillEllipse(new SolidBrush(Color.Red),U.X,U.Y, 5,5);
            timer1.Interval = int.Parse(numericUpDown2.Value.ToString());
            J = 0;
            timer1.Start();
        }

        private void timer1_Tick(object sender, EventArgs e)
        {


            Weeeeeee = new Point(U.X, U.Y);
            J += 1;
            int u =  R.Next(0, 4);//0 1 2 3 上下左右
            if (u == 0)
            {
                U.Y -= 5;
                XY[0] += 1;
            }
            else if (u == 1)
            {
                U.Y += 5;
                XY[1] += 1;
            }
            else if (u == 2)
            {
                U.X -= 5;
                XY[2] += 1;
            }
            else if (u == 3)
            {
                U.X += 5;
                XY[3] += 1;
            }

            G.FillEllipse(new SolidBrush(Color.Red), U.X, U.Y, 5, 5);
            G.FillEllipse(new SolidBrush(Color.Black), Weeeeeee.X, Weeeeeee.Y, 5, 5);

            if (J == O)
            {
                textBox1.Text = $"{XY[0].ToString()}    {(XY[0] / double.Parse(numericUpDown1.Value.ToString())) * 100}%";
                textBox2.Text = $"{XY[1].ToString()}    {(XY[1] / double.Parse(numericUpDown1.Value.ToString())) * 100}%";
                textBox3.Text = $"{XY[2].ToString()}    {(XY[2] / double.Parse(numericUpDown1.Value.ToString())) * 100}%";
                textBox4.Text = $"{XY[3].ToString()}    {(XY[3] / double.Parse(numericUpDown1.Value.ToString())) * 100}%";
                timer1.Stop();
            }
            else
            {
                textBox1.Text = XY[0].ToString();
                textBox2.Text = XY[1].ToString();
                textBox3.Text = XY[2].ToString();
                textBox4.Text = XY[3].ToString();
            }
        }
    }
}
