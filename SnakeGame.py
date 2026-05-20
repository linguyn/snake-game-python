from tkinter import * 
import random 

can_width = 500 
can_height = 500 
speed = 50
space_size = 10
body_parts = 2
snake_color = 'blue'
food_color = 'red'
bg_color = 'white'


class Snake: 
    def __init__(self): 
        self.body_size = body_parts
        self.coordinates = []
        self.squares = []
        
        for i in range(body_parts): 
            self.coordinates.append([0,0])
            
        for x,y in self.coordinates: 
            square = canvas.create_rectangle(x,y,x+space_size,y+space_size
                                             ,fill=snake_color)
            self.squares.append(square)
class Food: 
    def __init__(self): 
        
        x = random.randint(0,int((can_width/space_size)-1)) * space_size
        y = random.randint(0,int((can_height/space_size)-1)) * space_size
        
        self.cor = [x,y]
        canvas.create_rectangle(x,y,x+space_size,y+space_size, fill=food_color,
                                tag='food')

def turn(snake,food): 
    x,y = snake.coordinates[0]
    
    if direction == 'up': 
        y -= space_size
    elif direction == 'down': 
        y += space_size
    elif direction == 'left': 
        x -= space_size
    elif direction == 'right':  
        x += space_size
    
    snake.coordinates.insert(0,(x,y))
    
    square = canvas.create_rectangle(x,y,x+space_size,y+space_size,
                                     fill=snake_color)
    
    snake.squares.insert(0,square)
    
    if x == food.cor[0] and y == food.cor[1]: 
        global score
        score += 1
        label.config(text=f'Score:{score}')
        canvas.delete('food')
        food = Food()
        
    else: 
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]
        
    if collision(snake): 
        game_over() 
        
    window.after(speed, turn, snake, food)
    
    
def change_direction(new_direction): 
    global direction
    if new_direction == 'up': 
        if direction != 'down': 
            direction = new_direction
            
    elif new_direction == 'down': 
        if direction != 'up': 
            direction = new_direction
            
    elif new_direction == 'left': 
        if direction != 'right': 
            direction = new_direction
            
    elif new_direction == 'right': 
        if direction != 'left': 
            direction = new_direction
    

def collision(snake): 
    
    x,y = snake.coordinates[0]
    
    if x < 0 or x >= can_width: 
        return True
    if y < 0 or y >= can_height: 
        return True
    
    for part in snake.coordinates[1:]: 
        if x == part[0] and y == part[1]:
            return True 
    
    return False
        
def game_over(): 
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                       text='GAME OVER', fill='red', font=('Arial',50))


window = Tk() 

window.title("Snake Game")

score = 0 
direction = 'right'
label = Label(window, text=f'Score: {score}')
label.pack()


canvas = Canvas(window, bg= bg_color, height= can_height, width= can_width)
canvas.pack()

window.update() 

window_width = window.winfo_width()
window_height = window.winfo_height() 
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight() 

x = int((screen_width/2) - (window_width/2))
y = int((screen_height/2) - (window_height/2))

window.geometry(f'{window_width}x{window_height}+{x}+{y}')

window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))



snake = Snake() 
food = Food() 

turn(snake, food)

window.mainloop() 

