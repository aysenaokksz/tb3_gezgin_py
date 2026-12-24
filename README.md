# TurtleBot3 ile beş noktaya gitme

TurtleBot3, daha önce SLAM ile kaydettiğim `turtlebot3_world` haritasında beş noktaya sırayla gider. Hedefler `config/noktalar.yaml` dosyasındadır. Her satırdaki değerler `[x, y, yön]` şeklindedir; yön radyan cinsindendir. Program her noktanın sonucunu terminale yazar.

## Derleme

Paketi çalışma alanının `src` klasörüne koyduktan sonra:

```bash
source /opt/ros/humble/setup.bash
cd ~/turtlebot3_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

## Çalıştırma

Her yeni terminalde `source ~/turtlebot3_ws/install/setup.bash` komutunu çalıştırın. TurtleBot3 modeli `burger` seçili olmalı.

1. terminal, Gazebo:

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

2. terminal, kaydedilmiş haritayla navigasyon:

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_navigation2 navigation2.launch.py \
  use_sim_time:=True map:=$(ros2 pkg prefix --share tb3_gezgin_py)/maps/map.yaml
```

3. terminal, beş nokta:

```bash
ros2 run tb3_gezgin_py gezgin --ros-args \
  --params-file $(ros2 pkg prefix --share tb3_gezgin_py)/config/noktalar.yaml
```

`baslangic` değeri harita koordinat sisteminde robotun başlangıç konumudur. Robot başka bir konumdan başlatılırsa bu değer güncellenmelidir. Hedefleri de aynı YAML dosyasından değiştirebilirsiniz. Kaynak dosyayı değiştirdikten sonra paketi yeniden derleyin ve terminalde `source install/setup.bash` çalıştırın.

Harita dosyaları `maps/map.pgm` ve `maps/map.yaml` içindedir. Gazebo, Navigation2 ve gezginin aynı `ROS_DOMAIN_ID` değerini kullandığından emin olun.

## Deneme sonucu

```text
1. noktaya ulaşıldı.
2. noktaya ulaşıldı.
3. noktaya ulaşıldı.
4. noktaya ulaşıldı.
5. noktaya ulaşıldı.
```

Denemenin tam terminal çıktısı: [deneme_ciktisi.txt](deneme_ciktisi.txt).

## Gazebo ve RViz2

Kaydedilen harita Navigation2 ile açıldığında Gazebo ve RViz2 görünümü:

![Gazebo ve RViz2](gazebo_rviz.png)

