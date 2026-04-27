from pyscript import document, display
import numpy as np
# Suppress matplotlib font logs
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import matplotlib.pyplot as plt

data = {            #here to line 15 are just the data values
    "Monday": 0,
    "Tuesday": 0,
    "Wednesday": 0,
    "Thursday": 0,
    "Friday": 0
}
def save(event=None):                                       #here to line 24 are the data values and functions for when data values are manipulated
    day = document.getElementById("day").value
    abs = document.getElementById("absences").value
    output = document.getElementById("output")

    if abs == "":
        output.innerHTML = "Do not leave blank"
        return

    data[day] = int(abs)
    output.innerHTML = day + " logged!"

    document.getElementById("absences").value = ""

def show_graph(event=None):             #here to the end is the graph and labels the x and y axises, x being the number of abscences and y being the day of the week while the graph is titled abscences per day

    days = list(data.keys())
    values = list(data.values())

    x = np.arange(len(days))

    plt.figure()
    plt.plot(x, values, marker='o')
    plt.xticks(x, days)
    plt.title("Absences per Day")
    plt.xlabel("Day")
    plt.ylabel("Absences")
    plt.grid()
    plt.show()