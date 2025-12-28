library(ggplot2)
library(dplyr)

data <- read.csv('clean_student_data.csv')

data$studytime <- as.factor(data$studytime)
data$Status <- as.factor(data$Status)

#Attendance v/s final Grade
plot1 <- ggplot(data, aes(x=absences, y=G3)) +
    geom_point(aes(color=Status), size=3, alpha=0.7)+
    geom_smooth(method="lm", se= FALSE, color= "black")+
    labs(title = "Impact of Absences on final grades",
        x="Number of Absences",
        y="Final Grade (G3)") +
    theme_minimal()

#Study Time vs Average Score
plot2 <- ggplot(data, aes(x=studytime, y=Average_Score, fill=studytime)) +
  geom_boxplot() +
  labs(title="Study Time vs Average Scores",
       subtitle="1 = <2 hrs, 2 = 2-5 hrs, 3 = 5-10 hrs, 4 = >10 hrs",
       x="Weekly Study Time (Category)",
       y="Average Score") +
  theme_classic()

  #SAVE REPORTS
ggsave("report_absences_vs_grades.png", plot=plot1, width=8, height=6)
ggsave("report_studytime_impact.png", plot=plot2, width=8, height=6)

print("Graphs generated successfully: Check your project folder.")