import random 



class DataGenerator(): 

    
    def __init__ (self,ports_num,num_layouts,grid_size): 
        self.ports_num = ports_num
        self.layouts = []
        self.grid_size = grid_size
        self.next_id = 0
        self.num_layouts = num_layouts 
        

    def generateLayouts(self): 
        count = 0 
        while count < self.num_layouts: 
            layout = self.generateLayout() 

            if layout is not None:
                print("hit!") 
                self.layouts.append(layout)
                count += 1


    def generateLayout(self): 
        layout = self.generatePixels()
        if self.checkConnectivity(layout): 
            return layout
        return None 

    def generatePixels(self):
        #id 
        layout = {"layout_id":0,"pixels":[],"ports":[]}
        layout["layout_id"] = self.next_id
        self.next_id += 1 

        #pixels
        layout["pixels"] = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        coverage =   max(0, min( 1, random.gauss(mu=0.5, sigma=0.15))) 
        total_pixels = self.grid_size * self.grid_size
        pixels_required = round(total_pixels * coverage) 

        pixels = random.sample(range(0,total_pixels), pixels_required)

        for pixel in pixels: 
            row = pixel // self.grid_size
            col = pixel % self.grid_size
            layout["pixels"][row][col] = 1 



        # port locations 
        layout = self.placePorts(layout)

        return layout 
    
    
    def placePorts(self,layout): 
        middle_row = self.grid_size//2
        middle_column = middle_row 
        final_row = self.grid_size -1 
        final_column = final_row
       

        if self.ports_num == 2: 
            port1 = [middle_row,0]
            port2 = [middle_row,final_column]
            layout["ports"].append(port1)
            layout["ports"].append(port2)
            layout["pixels"][port1[0]][port1[1]] = 1 
            layout["pixels"][port2[0]][port2[1]] = 1 
            return layout
        
        elif self.ports_num == 3: 
            port1 = [middle_row,0]
            port2 = [middle_row,final_column]
            port3 = [0,middle_column]
            layout["ports"].append(port1)
            layout["ports"].append(port2)
            layout["ports"].append(port3)
            layout["pixels"][port1[0]][port1[1]] = 1 
            layout["pixels"][port2[0]][port2[1]] = 1 
            layout["pixels"][port3[0]][port3[1]] = 1 
            return layout

        elif self.ports_num == 4: 
            port1 = [middle_row,0]
            port2 = [middle_row,final_column]
            port3 = [0,middle_column]
            port4 = [final_row,middle_column]
            layout["ports"].append(port1)
            layout["ports"].append(port2)
            layout["ports"].append(port3)
            layout["ports"].append(port4)
            layout["pixels"][port1[0]][port1[1]] = 1 
            layout["pixels"][port2[0]][port2[1]] = 1 
            layout["pixels"][port3[0]][port3[1]] = 1 
            layout["pixels"][port4[0]][port4[1]] = 1 
            return layout
        
        else: 
            print("err invalid port number")
            return None


    def checkConnectivity(self,layout):
        if self.dfs(layout): 
            return True 
         
        return False 

    def dfs(self,layout,pixel=None,visited=None): 
        if visited is None: 
            visited =set()

        if pixel is None: 
        
            pixel = layout["ports"][0]

        if pixel == layout["ports"][1]: 
            return True

        visited.add(tuple(pixel))

        directions = [[-1,0],[0,-1],[-1,-1],[1,0],[0,1],[1,1]]

        for dr in directions: 
            next_row = pixel[0] + dr[0]
            next_column = pixel[1] + dr[1]

            if not (0 <= next_row < len(layout["pixels"])):
                continue

            if not (0 <= next_column < len(layout["pixels"][0])):
                continue

            if layout["pixels"][next_row][next_column] == 0:
                continue


            if (next_row,next_column) not in visited: 
                if self.dfs(layout,[next_row,next_column],visited): 
                    return True 

        return False 

        





        
    