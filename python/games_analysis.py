#!/usr/bin/env python3

# Using the games.csv dataset, perform the following analyses:
#Using numpy and pandas, load the games.csv dataset and display the first 5 rows.
import pandas as pd # for linear algebra
import numpy as np # for data processing 
import shutil
import os
import matplotlib.pyplot as plt # for data visualization
import seaborn as sns # for statistical data visualization

print(os.path.abspath(''))

df = pd.read_csv(r'games\games.csv')

print(df.head())

#The sales is in millions so need to change the column name to Millions
df_copy = df.copy()
df_copy.rename(columns={'Sales':'Sales (Millions)'}, inplace=True)
# Convert Release date to pandas Datetime
df_copy['Datetime'] = pd.to_datetime(df_copy.Release,format='%b-%y')
df_copy.head()


#Get the size of the data set
print('The dataset has {} rows and {} columns.'.format(df_copy.shape[0], df_copy.shape[1]))
#Finding 1: There are 175 rows and 7 columns

# Get statistical overview of data on numerical data
df_copy.describe()


#Get information of the dataframe
df_copy.info()
#The series colum has missing values.

df_copy.isnull().sum()
#Finding 2: There are 36 missing series values

# Percentage of missing values 
per_missing = round((df_copy.isnull().sum() / len(df_copy)) *100, 2)
per_missing
#Finding 3: 20.57% of the series column has missing values so that has been dropped


#Drop the rows with missing values
df_copy.dropna(inplace=True)
df_copy.isnull().sum() #No more missing values or use df_copy.isnull().any()

df_copy.info()

#The data set has been cleaned for analysis
#1. Which genre is the most popular ?
genre_counts = df_copy['Genre'].value_counts()
genre_counts = genre_counts.rename_axis('Genre').reset_index(name='Count')
genre_counts.to_csv(r"C:\Users\HP\genre_counts_a.csv", index=False) #save to csv file
#genre_counts.to_csv(r"C:\Users\HP\Documents\Data_Science_Proj\Python_Scripts\genre_counts_a.csv", index=False)
#genre_counts.to_csv(r"genre_counts_a.csv", index=False)

genre_counts

#Visualise the top 5 most popular genre
plt.figure(figsize = (10,7))
df_copy.Genre.value_counts().head().sort_values().plot(kind = 'barh', color = list('rgbkymc'))
plt.show()

#Finding 4: The top 5 genre are Real-time strategy, First-person shooter, Action role-playing, Role-playing game and MMORPG

##2. Which publisher published most of the games ?
top_publisher=df_copy['Publisher'].value_counts().head(1)
print(top_publisher)
#Visualise the top 5 publishers using a pie chart
plt.figure(figsize = (15,7)) #using s pie chart to visualize the top 5 publishers
df_copy.Publisher.value_counts().iloc[:5].plot(kind='pie', ylabel='')
plt.title("Top 5 Game Publishers", fontsize=(20))#labeling the plot
plt.show()

#Finding 5: Electronic Arts published most of the games

#3. Which developer developed most of the games ?
top_developer=df_copy['Developer'].value_counts().head(1)
print(top_developer)
# Finging 6: Blizzard entertainment developed most of the games

#Visualise the top 10 developers using a bar chart
plt.figure(figsize = (15,7))
df_copy.Developer.value_counts().iloc[:10].plot(kind='bar', color=('lightblue'))
#labeling the plot
plt.title("Top 10 Game Developers", fontsize=(20))
plt.ylabel("Number Of Games Developed", fontsize=(15))
plt.xlabel("Developers", fontsize=(15))
plt.xticks(rotation=30)
plt.show()


#4. Which series is the most popular ?
df_copy['Series'].value_counts().head(1)
# Finging 7: Command & Conquer developed most of the games


#5.Visualise by year the number of games released
df_copy['Year'] = df_copy['Datetime'].dt.year
df_copy['Year'].unique() #30 unique years


plt.figure(figsize=(15, 7)) # Create the count plot
sns.countplot(x='Year', data=df_copy)
plt.title("Total number of games by year", fontsize=(20))
plt.xlabel('Year', fontsize=15)
plt.ylabel('Count', fontsize=15)
plt.xticks(rotation=10)
plt.show()  # Show the plot


