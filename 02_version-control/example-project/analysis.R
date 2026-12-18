library(tidyverse)

dat <- read.csv("data.csv") |>
  mutate(
    holiday = factor(holiday),
    temp = temp * 41
  )

ggplot(dat, aes(x = temp, y = casual)) +
  geom_point(aes(color = factor(holiday), shape = factor(holiday)), size = 3) +
  geom_smooth() +
  scale_y_log10("Number of Casual Users") +
  scale_x_continuous(
    "Temperature (C)",
    labels = scales::label_number(suffix = "°C")
  ) +
  scale_color_brewer("Holiday", palette = "Set2", labels = c("No", "Yes")) +
  scale_shape_discrete("Holiday", labels = c("No", "Yes")) +
  theme_bw()
