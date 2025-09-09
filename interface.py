from math import dist

import pygame
from pygame import gfxdraw
from pygame.locals import *

from constants import *

def log(*args):
    for a in args:
        print(a)

class Interface:

    screen = None
    
    def __init__(self,
                 screen_width = 800,
                 screen_height = 600,
                 fps = 20,
                 background_color = GRAY(),
                 draw_containers = False):
        if Interface.screen == None:
            pygame.init()
            pygame.font.init()
            self.clock = pygame.time.Clock()
            self.screen_size = (screen_width,
                                screen_height)
            Interface.screen = pygame.display.set_mode(
                self.screen_size,
                RESIZABLE
                )
            self.time = 0
            self.fps = fps
            self.elements = list()
            self.draw_containers = draw_containers
            self.background_color = background_color
        else:
            raise Exception()

    def __del__(self):
        pygame.quit()
        screen = None
        
    def __getitem__(self, item):
        return self.get_elements()[item]
    
    def add_element(self,
                    type_,
                    position,
                    name = "DefaultName",
                    **kwds):
        if type(position) == type(str()):
            position = self.get_elements()[position]
        temp = eval(type_)(
            name = name,
            position = position,
            **kwds,
            )
        while temp.name in self.get_elements():
            try:
                digits = 2
                try:
                    int(temp.name[-digits])
                except:
                    digits = 1
                temp.name = temp.name[:-digits] + str(int(temp.name[-digits:]) + 1)
            except:
                temp.name += "0"
        self.elements.append(temp)
        if (type(temp.position) != type(list())
            and temp.position != Interface.screen):
            temp.position.add_children(temp)
        return temp

    def get_elements(self):
        elementsdict = {}
        for element in self.elements:
            elementsdict[element.name] = element
        return elementsdict

    def show(self):
        for i, e in enumerate(self.elements):
            print()
            print(f"#{i} - {e}")
            print(e.__dict__)
            try:
                print(e.name, "a child of", e.position.name, '\n' ,"in", str(e.get_position(who = e)))
            except Exception as ex:
                print(e.name, "a child of", e.position)
                print(ex)
            if e.is_container:
                print("It's children:")
                print(e.children)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    return
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for element in self.elements:
                        if element.active:
                            if element.hover():
                                element.action()
                if event.type == pygame.MOUSEBUTTONUP:
                    for element in self.elements:
                        if element.active:
                            if element.hover() or element.snap:
                                element.unclick()
        
            Interface.screen.fill(self.background_color)

            # Render
            if self.draw_containers:
                for element in self.elements:
                    element.draw()
            else:
                for element in self.elements:
                    if not element.is_container:
                        element.draw()
            
            # Essentials
            pygame.display.flip()
            self.clock.tick(self.fps)

class Shape:

    def __init__(self,
                 color = BLACK,
                 **kwds):
        self.color = color
    
    def get_width(self):
        if self.hover():
            return self.width * 2
        return self.width
    
    def get_color(self):
        return self.color
    
    def draw(self):
        raise Exception("Not overloaded draw() call")

    def hover(self):
        raise Exception("Not overloaded hover() call")

class Circle(Shape):
    
    def __init__(self,
                 radius = None,
                 width = 1,
                 **kwds):
        super().__init__(**kwds)
        self.radius = radius
        self.width = width

    def get_radius(self):
        if self.radius == None:
            return self.position.get_radius(who = self)
        return self.radius
    
    def draw(self):
##        pygame.draw.circle(
##            Interface.screen,
##            color = self.get_color(),
##            radius = self.get_radius(),
##            width = self.get_width(),
##            center = self.get_position(who = self))
        try:
            gfxdraw.aacircle(
                Interface.screen,
                int(self.get_position(who = self)[0]),
                int(self.get_position(who = self)[1]),
                int(self.get_radius()),
                self.get_color(),)
            gfxdraw.aacircle(
                Interface.screen,
                int(self.get_position(who = self)[0]),
                int(self.get_position(who = self)[1]),
                int(self.get_radius())-1,
                self.get_color(),)
            if self.get_width() == 0:
                gfxdraw.filled_circle(
                    Interface.screen,
                    int(self.get_position(who = self)[0]),
                    int(self.get_position(who = self)[1]),
                    int(self.get_radius()),
                    self.get_color(),
                    )
        except:
            pass
            

    def hover(self):
        if dist(
            self.get_position(who = self),
            pygame.mouse.get_pos()
            ) < self.get_radius():
            return True
        return False

class Rectangle(Shape):
    
    def __init__(self,
                 length = None,
                 height = None,
                 width = 1,
                 **kwds):
        super().__init__(**kwds)
        self.length = length
        self.height = height
        self.width = width
    
    def hover(self):
        if (0
            < pygame.mouse.get_pos()[0] - self.get_position(who = self)[0] + self.get_length()/2
            < self.get_length()
            and 0
            < pygame.mouse.get_pos()[1] - self.get_position(who = self)[1] + self.get_height()/2
            < self.get_height()):
            return True
        return False

    def get_length(self):
        if self.length == None:
            return self.position.get_length(who = self)
        return self.length
    
    def get_height(self):
        if self.height == None:
            return self.position.get_height(who = self)
        return self.height
    
    def draw(self):
        pos = self.get_position(who = self)
        rect = (
            pos[0] - self.get_length()/2,
            pos[1] - self.get_height()/2,
            self.get_length(),
            self.get_height()
            )
        pygame.draw.rect(
            Interface.screen,
            color = self.get_color(),
            rect = rect,
            width = self.get_width()
            )

class Element:
    
    def __init__(self,
                 name = "Default name",
                 position = (0,0),
                 **kwds):
        self.name = name
        self.position = position
        self.is_container = False
        self.active = False

    def get_position(self, who = None):
        if type(self.position) == type(list()):
            if len(self.position) == 2:
                return self.position
            raise Exception("Wrong position length")
        return self.position.get_position(who = self)

class ActiveElement(Element):
    
    def __init__(self,
                 pressed = False,
                 lmb_action = None,
                 lmb_action_args = (),
                 lmb_off_action = None,
                 lmb_off_action_args = (),
                 rmb_action = None,
                 rmb_action_args = (),
                 unclick_action = None,
                 unclick_action_args = (),
                 **kwds):
        super().__init__(**kwds)
        self.active = True
        self.snap = False
        self.pressed = pressed
        
        self.lmb_action_args = lmb_action_args
        if lmb_action == None:
            self.lmb_action = self.default_action
        else:
            self.lmb_action = lmb_action
            
        self.lmb_off_action_args = lmb_off_action_args
        if lmb_off_action == None:
            self.lmb_off_action = self.default_action
        else:
            self.lmb_off_action = lmb_off_action
            
        self.rmb_action_args = rmb_action_args
        if rmb_action == None:
            self.rmb_action = self.default_action
        else:
            self.rmb_action = rmb_action
            
        self.unclick_action_args = unclick_action_args
        if unclick_action == None:
            self.unclick_action = self.default_action
        else:
            self.unclick_action = unclick_action

    def action(self):
        if self.pressed:
            if pygame.mouse.get_pressed()[0]:
                self.lmb_action(*self.lmb_action_args)
            if pygame.mouse.get_pressed()[2]:
                self.rmb_action(*self.rmb_action_args)
        else:
            if pygame.mouse.get_pressed()[0]:
                self.lmb_off_action(*self.lmb_off_action_args)
            if pygame.mouse.get_pressed()[2]:
                self.rmb_off_action(*self.rmb_off_action_args)
        
    def unclick(self):
        self.unclick_action(*self.unclick_action_args)

    def default_action(self):
        print(self.name, "is clicked")
        
    def get_width(self):
        width = self.width
        if self.pressed:
            width *= 0
        return width

    def get_color(self):
        color = list(self.color)
        if self.hover():
            for c in range(3):
                color[c] = min(255, color[c] + 80)
        return color
    

class Button(ActiveElement):
    
    def __init__(self,
                 toggle = True,
                 **kwds):
        super().__init__(**kwds)
        self.toggle = toggle

    def action(self):
        self.pressed = not self.pressed
        super().action()
        
    def unclick(self):
        super().unclick()
        if not self.toggle:
            self.pressed = not self.pressed   
        

class RButton(Button, Rectangle):
    
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        Rectangle.__init__(self, **kwds)

class CButton(Button, Circle):
    
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        Circle.__init__(self, **kwds)


class Slider(ActiveElement):

    def __init__(self,
                 minimum = 0,
                 maximum = 100,
                 reverse = False,
                 initial_state = 0.5,
                 slider_height = 1,
                 slider_length = None,
                 **kwds):
        super().__init__(**kwds)
        self.minimum = minimum
        self.maximum = maximum
        self.reverse = reverse
        self.state = initial_state
        self.slider_height = slider_height
        self.slider_length = slider_length
        self.active = True
        
    def get_value(self):
        if self.reverse:
            return self.minimum * (1 - self.state) + self.maximum * self.state
        return self.maximum * (1 - self.state) + self.minimum * self.state
        
    def get_int_value(self):
        if self.reverse:
            return int(self.minimum * (1 - self.state) + self.maximum * self.state)
        return int(self.maximum * (1 - self.state) + self.minimum * self.state)

    def action(self):
        self.snap = not self.snap

    def unclick(self):
        self.snap = not self.snap
        if not self.snap:
            self.lmb_action(*self.lmb_action_args)
            
    def frame(self):
        pass
    
    def draw(self):
        self.frame()
        pygame.draw.rect(
            Interface.screen,
            color = self.color,
            width = self.width,
            rect = self.get_body_rect()
            )

class VSlider(Slider):

    def get_slider_length(self):
        if self.slider_length == None:
            corners = self.position.get_corners(who = self)
            return corners[1][1] - corners[0][1]
        return self.slider_length
    
    def get_body_rect(self):
        slider_body_rect = (
            super().get_position()[0] - self.slider_height/2,
            super().get_position()[1] - self.get_slider_length()/2,
            self.slider_height,
            self.get_slider_length(),
            )
        return slider_body_rect
        
    def get_rect(self, who = None):
        slider_rect = (
            self.get_position(who = self)[0] - self.length / 2,
            self.get_position(who = self)[1] - self.height / 2,
            self.length,
            self.height
            )
        return slider_rect

    def get_position(self, who = None):
        center = super().get_position(who = self)
        x = center[0]
        y = center[1] + self.get_slider_length() * (self.state - 0.5)
        return [x, y]
    
    def frame(self):
        if self.snap:
            self.state = min(1,
                max(0,
                (pygame.mouse.get_pos()[1]
                 - super().get_position(who = self)[1]
                 + self.get_slider_length() / 2
                 ) / self.get_slider_length() 
                ))

     
class VRSlider(VSlider, Rectangle):

    def __init__(self,
                 height = 10,
                 length = 10,
                 **kwds):
        super().__init__(**kwds)
        Rectangle.__init__(self,
                           height = length,
                           length = height,
                           **kwds)
    
    def draw(self):
        super().draw()
        pygame.draw.rect(
            Interface.screen,
            color = self.color,
            width = self.get_width(),
            rect = self.get_rect(who = self)
            )
        
class VCSlider(VSlider, Circle):
    
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        Circle.__init__(self,
                        **kwds)

    def draw(self):
        super().draw()
        pygame.draw.circle(
            Interface.screen,
            color = self.color,
            width = self.get_width(),
            radius = self.radius,
            center = self.get_position(who = self)
            )

class HSlider(Slider):

    def get_slider_length(self):
        if self.slider_length == None:
            corners = self.position.get_corners(who = self)
            return corners[1][0] - corners[0][0]
        return self.slider_length
        
    def get_body_rect(self):
        slider_body_rect = (
            super().get_position()[0] - self.get_slider_length()/2,
            super().get_position()[1] - self.slider_height/2,
            self.get_slider_length(),
            self.slider_height,
            )
        return slider_body_rect
        
    def get_rect(self, who = None):
        slider_rect = (
            self.get_position(who = self)[0] - self.length / 2,
            self.get_position(who = self)[1] - self.height / 2,
            self.length,
            self.height
            )
        return slider_rect

    def get_position(self, who = None):
        center = super().get_position(who = self)
        x = center[0] + self.get_slider_length() * (self.state - 0.5)
        y = center[1]
        return [x, y]
           
    def frame(self):
        if self.snap:
            self.state = min(1,
                max(0,
                (pygame.mouse.get_pos()[0]
                 - super().get_position(who = self)[0]
                 + self.get_slider_length() / 2
                 ) / self.get_slider_length() 
                ))
        
class HRSlider(HSlider, Rectangle):
    
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        Rectangle.__init__(self,
                        **kwds)
    def draw(self):
        super().draw()
        pygame.draw.rect(
            Interface.screen,
            color = self.color,
            width = self.get_width(),
            rect = self.get_rect(who = self)
            )
               
class HCSlider(HSlider, Circle):
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        Circle.__init__(self,
                        **kwds)
    def draw(self):
        super().draw()
        pygame.draw.circle(
            Interface.screen,
            color = self.color,
            width = self.get_width(),
            radius = self.radius,
            center = self.get_position(who = self)
            )

class Container(Element):
    
    def __init__(self,
                 anchors = [
                     [0, 0], # x0, y0
                     [1, 1]
                     ],
                 **kwds):
        super().__init__(**kwds)
        self.anchors = anchors
        if (anchors[0][0] > 1
            or anchors[0][1] > 1
            or anchors[1][0] > 1
            or anchors[1][1] > 1):
            self.anchors = [
                [anchors[i][j] / 100 for j in range(2)
                 ] for i in range(2)
                ]
        self.children = list()
        self.is_container = True

    def get_corners(self, who = None):
        origin = self.position.get_rect(who = self)
        size = origin[2:]
        corners = [
            [origin[0] + size[0] * self.anchors[0][0],
             origin[1] + size[1] * self.anchors[0][1]],
            
            [origin[0] + size[0] * (self.anchors[1][0]),
             origin[1] + size[1] * (self.anchors[1][1])]
            ]
        return corners

    def get_rect(self, who = None):
        if self.position == Interface.screen:
            rect = Interface.screen.get_rect()
        else:
            rect = self.position.get_rect(who = self)
        newrect = [
            rect[0] + rect[2] * self.anchors[0][0],
            rect[1] + rect[3] * self.anchors[0][1],
            rect[2] * (self.anchors[1][0] - self.anchors[0][0]),
            rect[3] * (self.anchors[1][1] - self.anchors[0][1])
            ]
        return newrect
        
    def draw(self):
        raise Exception(f"Container {self.name} called not overloaded draw()")

    def add_children(self, who):
        self.children.append(who)

    def get_length(self, who = None):
        corners = self.get_corners(who = who)
        return corners[1][0] - corners[0][0]
    
    def get_height(self, who = None):
        corners = self.get_corners(who = who)
        return corners[1][1] - corners[0][1]

    def get_radius(self, who = None):
        return min(self.get_length(who = who),
                   self.get_height(who = who)) / 2

class MarginContainer(Container):

    def __init__(self,
                 margin = 10,
                 **kwds):
        super().__init__(**kwds)
        self.margin = margin

    def get_position(self, who = None):
        corners = self.get_corners(who = self)
        position = (
            (corners[0][0] + corners[1][0]) / 2,
            (corners[0][1] + corners[1][1]) / 2
            )
        return position

    def get_rect(self, who = None):
        rect = super().get_rect(who = self)
        inrect = [
            rect[0] + self.margin,
            rect[1] + self.margin,
            rect[2] - 2 * self.margin,
            rect[3] - 2 * self.margin
            ]
        return inrect

    def get_both_rect(self):
        rect = super().get_rect(who = self)
        inrect = [
            rect[0] + self.margin,
            rect[1] + self.margin,
            rect[2] - 2 * self.margin,
            rect[3] - 2 * self.margin
            ]
        return inrect, rect
    
    def get_corners(self, who = None):
        actual_corners = super().get_corners(who = self)
        corners = [
            [actual_corners[0][0] + self.margin,
             actual_corners[0][1] + self.margin],
            
            [actual_corners[1][0] - self.margin,
             actual_corners[1][1] - self.margin]
            ]
        return corners
    
    def draw(self):
        inrect, outrect = self.get_both_rect()
        pygame.draw.rect(Interface.screen,
                         rect = inrect,
                         color = DARK_RED,
                         width = 1)
        pygame.draw.rect(Interface.screen,
                         rect = outrect,
                         color = RED,
                         width = 1)
        
class MultipleChildrenContainer(Container):
    
    def __init__(self,
                 **kwds):
        super().__init__(**kwds)
        self.children = dict()
        self.child_place = 0
    
    def add_children(self, who):
        self.children[who.name] = self.child_place
        self.child_place += 1
    
    def get_position(self, who = None):
        corners = self.get_corners(who = who)
        position = (
            (corners[0][0] + corners[1][0]) / 2,
            (corners[0][1] + corners[1][1]) / 2
            )
        return position
    
class HBox(MultipleChildrenContainer):

    def get_rect(self, who):
        rect = super().get_rect(who = self)
        span = rect[2] / self.child_place
        temprect = (
            rect[0] + span * self.children[who.name],
            rect[1],
            span,
            rect[3],
            )
        return temprect

    def get_corners(self, who):
        actual_corners = super().get_corners(who = self)
        span = (actual_corners[1][0] - actual_corners[0][0]) / self.child_place
        corners = [
            [actual_corners[0][0] + span * (self.children[who.name]),
             actual_corners[0][1]],

            [actual_corners[0][0] + span * (self.children[who.name] + 1),
             actual_corners[1][1]]
            ]
        return corners
    
    def draw(self):
        pygame.draw.rect(Interface.screen,
                         rect = super().get_rect(who = self),
                         color = GREEN,
                         width = 1)

class VBox(MultipleChildrenContainer):
    
    def get_rect(self, who):
        rect = super().get_rect(who = self)
        span = rect[3] / self.child_place
        temprect = (
            rect[0],
            rect[1] + span * self.children[who.name],
            rect[2],
            span,
            )
        return temprect

    def get_corners(self, who):
        actual_corners = super().get_corners(who = self)
        span = (actual_corners[1][1] - actual_corners[0][1]) / self.child_place
        corners = [
            [actual_corners[0][0],
             actual_corners[0][1] + span * (self.children[who.name])],

            [actual_corners[1][0],
             actual_corners[0][1] + span * (self.children[who.name] + 1)]
            ]
        return corners
    
    def draw(self):
        pygame.draw.rect(Interface.screen,
                         rect = super().get_rect(who = self),
                         color = YELLOW,
                         width = 1)
        
class SplitContainer(MultipleChildrenContainer):
    
    def __init__(self,
                 split = 0.5,
                 **kwds):
        super().__init__(**kwds)
        self.split = split
        if self.split > 1:
            self.split /= 100

    def add_children(self, who):
        super().add_children(who = who)
        if self.child_place > 2:
            raise Exception(f"Too many children of {self.name}")
        
class HSplitContainer(SplitContainer):

    def get_rect(self, who):
        rect = super().get_rect(who = self)
        if self.children[who.name] == 0:
            return (
                rect[0],
                rect[1],
                rect[2] * self.split,
                rect[3],
                )
        return (
            rect[0] + rect[2] * self.split,
            rect[1],
            rect[2] * (1 - self.split),
            rect[3],
            )

    def get_corners(self, who):
        actual_corners = super().get_corners(who = self)
        span = (actual_corners[1][0] - actual_corners[0][0]) * self.split
        if self.children[who.name] == 0:
            return [
                [actual_corners[0][0],
                 actual_corners[0][1]],

                [actual_corners[0][0] + span,
                 actual_corners[1][1]]
                ]
        return [
            [actual_corners[0][0] + span,
             actual_corners[0][1]],

            [actual_corners[1][0],
             actual_corners[1][1]]
            ]
    
    def draw(self):
        pygame.draw.rect(Interface.screen,
                         rect = super().get_rect(who = self),
                         color = LIGHT_GREEN,
                         width = 1)
        
class VSplitContainer(SplitContainer):
    
    def get_rect(self, who):
        rect = super().get_rect(who = who)
        if self.children[who.name] == 0:
            return (
                rect[0],
                rect[1],
                rect[2],
                rect[3] * self.split,
                )
        return (
            rect[0],
            rect[1] + rect[3] * self.split,
            rect[2],
            rect[3] * (1 - self.split),
            )

    def get_corners(self, who):
        actual_corners = super().get_corners(who = who)
        span = (actual_corners[1][1] - actual_corners[0][1]) * self.split
        if self.children[who.name] == 0:
            return [
                [actual_corners[0][0],
                 actual_corners[0][1]],

                [actual_corners[1][0],
                 actual_corners[0][1] + span]
                ]
        return [
            [actual_corners[0][0],
             actual_corners[0][1] + span],

            [actual_corners[1][0],
             actual_corners[1][1]]
            ]
        
    def draw(self):
        pygame.draw.rect(Interface.screen,
                         rect = super().get_rect(who = self),
                         color = LIGHT_YELLOW,
                         width = 1)

class Blitable(Element):
    def __init__(self,
                 transform = False,
                 **kwds):
        super().__init__(**kwds)
        self.transform = transform
        self.surface = None

    def transformate(self):
        try:
            if self.transform:
                corners = self.position.get_corners(who = self)
                self.surface = pygame.transform.scale(
                    self.surface, (corners[1][0] - corners[0][0],
                                 corners[1][1] - corners[0][1])
                    )
        except:
            pass
    
class Image(Blitable):
    
    def __init__(self,
                 filename = "default_image",
                 **kwds):
        super().__init__(**kwds)
        self.surface = pygame.image.load("sprites/" + filename + ".png")
    
    def draw(self):
        self.transformate()
        Interface.screen.blit(self.surface,
                              self.surface.get_rect(
                                  center = self.get_position(who = self)
                                  )
                              )
                  
class Text(Blitable):
    def __init__(self,
                 text = "Default",
                 font = "Comic Sans MS",
                 font_size = 50,
                 color = BLACK,
                 **kwds):
        super().__init__(**kwds)
        self.font = pygame.font.SysFont(font, font_size)
        self.color = color
        self.surface = self.font.render(str(text), True, self.color)

    def set_text(self, text):
        self.surface = self.font.render(str(text), True, self.color)
    
    def draw(self):
        self.transformate()
        Interface.screen.blit(
            self.surface,
            self.surface.get_rect(
                center = self.get_position(who = self))
            )
        





        
    
