#import math

#import pygame

from interface import Interface
from driver import Driver
from constants import *
import elements

# Initialization part
interface = Interface(background_color = GRAY(200),
                      draw_containers = False)
main = interface.add_element(
    type_ = "MarginContainer",
    name = "main",
    position = Interface.screen,
    margin = 10,
    )
interface.add_element(
    type_ = "HSplitContainer",
    name = "comsplit",
    position = main,
    split = 10
    )
com_box = interface.add_element(
    type_ = "VBox",
    name = "combox",
    position = "comsplit"
    )
driver = Driver()

def place_placeholder(pos):
    text = " "
    if interface.draw_containers:
        text = "placeholder"
    interface.add_element(type_ = "Text",
        name = "placeholder",
        position = pos,
        text = text,
        transform = True)

# Add elements part

# Buttons functions
def open_port(port, who):
    for button in com_buttons:
        if button.name == who:
            continue
        button.pressed = False
    driver.open(port)
    
def close_port():
    driver.close()

def write_set_speed(id_, slider):
    driver.set_speed(id_, slider.get_int_value())

def set_text(text_element,
             slider):
    text_element.set_text(eval(slider).get_int_value())

def start_motors():
    driver.run()
    
def stop_motors():
    driver.stop()
    
# Com ports openers
ports = 20
com_buttons = list()
for i in Driver.get_ports():
    interface.add_element(type_ = "HSplitContainer",
        name = i+"split",
        position = com_box,
        split = 20)
    com_buttons.append(interface.add_element(type_ = "CButton",
        name = i+"button",
        position = i+"split",
        lmb_action = open_port,
        lmb_action_args = (i,i+"button"),
        lmb_off_action = close_port,
        color = BLACK,
        width = 2)
                       )
    interface.add_element(type_ = "Text",
        name = i+"text",
        position = i+"split",
        text = i,
        font_size = 20,)
    ports -= 1
while ports > 0: # Placing placeholder
    ports -= 1
    place_placeholder(com_box)

# Main interface
interface.add_element(type_ = "VSplitContainer",
    name = "logosplit",
    position = main,
    split = 10)
interface.add_element(type_ = "Image",
                      name = "logo",
                      position = "logosplit",
                      filename = "logo")
interface.add_element(type_ = "VSplitContainer",
                      name = "startsplit",
                      position = "logosplit",
                      split = 80)
main = interface.add_element(type_ = "HBox",
                      name = "mainbox",
                      position = "startsplit",)
# Motor image, slider VBoxes
place_placeholder("mainbox")
interface.add_element(type_ = "VBox",
                      name = "s3box",
                      position = main,
                      )
interface.add_element(type_ = "VBox",
                      name = "s3boxup",
                      position = "s3box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s3boxdown",
                      position = "s3box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s4box",
                      position = main,
                      )
interface.add_element(type_ = "VBox",
                      name = "s4boxup",
                      position = "s4box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s4boxdown",
                      position = "s4box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s1box",
                      position = main,
                      )
interface.add_element(type_ = "VBox",
                      name = "s1boxup",
                      position = "s1box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s1boxdown",
                      position = "s1box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s2box",
                      position = main,
                      )
interface.add_element(type_ = "VBox",
                      name = "s2boxup",
                      position = "s2box",
                      )
interface.add_element(type_ = "VBox",
                      name = "s2boxdown",
                      position = "s2box",
                      )
place_placeholder("mainbox")

# Motor title
interface.add_element(type_ = "Text",
                                name = "s3title",
                                position = "s3boxup",
                                text = "S3 motor",
                      font_size = 25,
                                )
interface.add_element(type_ = "Text",
                                name = "s4title",
                                position = "s4boxup",
                                text = "S4 motor",
                      font_size = 25,
                                )
interface.add_element(type_ = "Text",
                                name = "s1title",
                                position = "s1boxup",
                                text = "S1 motor",
                      font_size = 25,
                                )
interface.add_element(type_ = "Text",
                                name = "s2title",
                                position = "s2boxup",
                                text = "S2 motor",
                      font_size = 25,
                                )
# Motor image
interface.add_element(type_ = "Image",
                      position = "s3boxup",
                      name = "s3image",
                      filename = "s3",
                      )
interface.add_element(type_ = "Image",
                      position = "s4boxup",
                      name = "s4image",
                      filename = "s4",
                      )
interface.add_element(type_ = "Image",
                      position = "s1boxup",
                      name = "s1image",
                      filename = "s1",
                      )
interface.add_element(type_ = "Image",
                      position = "s2boxup",
                      name = "s2image",
                      filename = "s2",
                      )
# Slider value
s3value = interface.add_element(type_ = "Text",
                                name = "s3value",
                                position = "s3boxdown",
                                text = 0.00,
                                )
s4value = interface.add_element(type_ = "Text",
                                name = "s4value",
                                position = "s4boxdown",
                                text = 0.00,
                                )
s1value = interface.add_element(type_ = "Text",
                                name = "s1value",
                                position = "s1boxdown",
                                text = 0.00,
                                )
s2value = interface.add_element(type_ = "Text",
                                name = "s2value",
                                position = "s2boxdown",
                                text = 0.00,
                                )
# Sliders
interface.add_element(type_ = "HBox", #s3
                      name = "s3sliderandbuttonbox",
                      position = "s3boxdown",
                      )
s3slider = interface.add_element(type_ = "VRSlider",
                      name = "s3slider",
                      position = "s3sliderandbuttonbox",
                      lmb_action = set_text,
                      lmb_action_args = (s3value, "s3slider")
                      )
s3button = interface.add_element(type_ = "RButton",
                                 name = "s3button",
                                 position = "s3sliderandbuttonbox",
                                 lmb_action = write_set_speed,
                                 lmb_action_args = (3, s3slider),
                                 toggle = False,
                                 width = 2,
                                 )
interface.add_element(type_ = "HBox", #s4
                      name = "s4sliderandbuttonbox",
                      position = "s4boxdown",
                      )
s4slider = interface.add_element(type_ = "VRSlider",
                      name = "s4slider",
                      position = "s4sliderandbuttonbox",
                      lmb_action = set_text,
                      lmb_action_args = (s4value, "s4slider")
                      )
s4button = interface.add_element(type_ = "RButton",
                                 name = "s4button",
                                 position = "s4sliderandbuttonbox",
                                 lmb_action = write_set_speed,
                                 lmb_action_args = (4, s4slider),
                                 toggle = False,
                                 width = 2,
                                 )
interface.add_element(type_ = "HBox", #s1
                      name = "s1sliderandbuttonbox",
                      position = "s1boxdown",
                      )
s1slider = interface.add_element(type_ = "VRSlider",
                      name = "s1slider",
                      position = "s1sliderandbuttonbox",
                      lmb_action = set_text,
                      lmb_action_args = (s1value, "s1slider")
                      )
s1button = interface.add_element(type_ = "RButton",
                                 name = "s1button",
                                 position = "s1sliderandbuttonbox",
                                 lmb_action = write_set_speed,
                                 lmb_action_args = (1, s1slider),
                                 toggle = False,
                                 width = 2,
                                 )
interface.add_element(type_ = "HBox", #s2
                      name = "s2sliderandbuttonbox",
                      position = "s2boxdown",
                      )
s2slider = interface.add_element(type_ = "VRSlider",
                      name = "s2slider",
                      position = "s2sliderandbuttonbox",
                      lmb_action = set_text,
                      lmb_action_args = (s2value, "s2slider")
                      )
s2button = interface.add_element(type_ = "RButton",
                                 name = "s2button",
                                 position = "s2sliderandbuttonbox",
                                 lmb_action = write_set_speed,
                                 lmb_action_args = (2, s2slider),
                                 toggle = False,
                                 width = 2,
                                 )

# Start button
startbox = interface.add_element(type_ = "MarginContainer",
                                 name = "startbox",
                                 position = "startsplit",
                                 margin = 30)
startbutton = interface.add_element(type_ = "RButton",
                                    name = "startbutton",
                                    position = "startbox",
                                    lmb_action = start_motors,
                                    lmb_off_action = stop_motors,
                                    width = 3,
                                    color = GREEN,
                                    length = 400
                                    )
startbutton = interface.add_element(type_ = "Text",
                                    name = "starttext",
                                    position = "startbox",
                                    text = "Старт/стоп",
                                    font_size = 30,
                                    color = BLACK
                                    )

# Run part
interface.run()

# Aftermath
del interface
del driver

