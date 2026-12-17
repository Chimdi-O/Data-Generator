from DataGenerator import DataGenerator 
from Visualiser import visualise_layouts


datagenerator = DataGenerator(ports_num=2,num_layouts=1000,grid_size=11)
datagenerator.generateLayouts()

visualise_layouts(datagenerator.layouts,10)