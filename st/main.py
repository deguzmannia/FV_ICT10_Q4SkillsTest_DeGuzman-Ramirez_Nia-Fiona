from pyscript import document, display
import numpy as np


# Suppress matplotlib font logs
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt


days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
absences = np.array([0, 0, 0, 0, 0])


def add_data(e): #adds data
    day = document.getElementById("day").value
    num = document.getElementById("absences").value


    if num == "":
        return


    # Update the absences array
    for i in range(len(days)):
        if days[i] == day:
            absences[i] = int(num)

    btn = document.getElementById("submitBtn") #makes the button say the submission is successful
    btn.textContent = "Submit Successful ✓"


def show_graph(e):
    plt.clf()


    #clears old graph
    document.getElementById("plot").innerHTML = ""


    plt.plot(days, absences, marker='o') #for the graph shows the weekly attendance the day and the number of absences
    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Day")
    plt.ylabel("Number of Absences")


    display(plt, target="plot")


def reset_data(e):
    for i in range(len(absences)):
        absences[i] = 0


    document.getElementById("absences").value = ""


    plt.clf()


    # clear old graph
    document.getElementById("plot").innerHTML = ""


    plt.plot(days, absences, marker='o')
    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Day")
    plt.ylabel("Number of Absences")


    display(plt, target="plot")

