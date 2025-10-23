Introduction:
A Raspberry Pi is a simple single board computer that can be used for a wide variety of projects and activities. This board was developed initially by a charity created in the UK in 2012, made with the intention to make computer education easier. 
For this project, we utilized a raspberry pi in order to solve a specific issue. 
Specifically, we used a Raspberry Pi 3 B+, a desktop computer, and a photoresistor (light sensor) to create our project. The light sensor was able to send both a physical and software indication on whether there was light in the room. 
This project idea stemmed from a facet in daily life, where our desktops are usually not turned off in order to shave off a few seconds of start time and get to work or gaming faster. 
Unfortunately, this wastes power and increases energy bills when done over a long period of time.
Therefore, for our project, we wanted to address a source of energy conservation from computers by setting up a Raspberry Pi to shut off a computer system when it detects that there are no lights on. 
To further challenge ourselves we also included functionality to turn the system back on when lights are detected. 
Our goal for this project was simple: Implement a system on a raspberry pi that would allow the user to remotely turn off and on a computer based on lighting.

Problem Characterization:
Personal computers (PC) are something that has become increasingly used in everyday life in recent decades. From the necessity in work environments to use at home, many people have become increasingly reliant on PCs. 
However, it can be easy to forget about the environmental impact personal computers can have on energy usage. 
Computers can spend upwards of 40% of their time sitting there idle[1], meaning that they can spend a significant portion of the day doing nothing but consuming energy. 
With this consideration, we wanted to create a project that would minimize this idle energy consumption.
Current research has a focus on solutions that can be used in industry or explores the raw energy consumption a PC uses, but lacks emphasis on solutions that individuals can do to better lessen the amount of energy we use [2,3]. 
While the individual impact of everyday small practices of energy conservation is debatable, we decided to focus on that for this project as it was something we could do with the resources and time available.
From personal experience, we have all likely left our computer running when we didn’t need to, whether it be forgetting to turn it off before going to bed, or leaving it on before going to class. 
Depending on what applications are running in the background, or what type of hardware is being used, PCs sitting in idle can end up wasting a large amount of energy for no reason. 
After some deliberation, our team came up with the proposal of utilizing the raspberry pi to remotely shut down a computer when it was spending time in idle. 
This would be a project that could be simple to use and have an individual impact on the problem we were interested in. 
This came with a key issue; sitting in idle is not exactly something that would be easy for the OS running the system to detect. 
Perhaps a system looks like it's sitting in idle, but it's actually being used to download something important, or running a program that takes a long time. A user could be thinking about what to write in a word project, or they could have walked away from the computer. 
This could lead to a vague and uncertain definition of what sitting in idle means, and if dealt with improperly, lead to the computer shutting off when it's not wanted. 
To address this vagueness, we decided to look at external factors that might indicate that a computer would be less likely to be in use. This led us to a simple solution: light. 

Proposed Solution
Although this may not apply to everyone, many people would shut off the lights in their rooms when they are leaving the house or going to sleep. This factor led us to consider the use of light sensors to detect the light in a room. Our solution to our problem was seemingly simple; we would use our raspberry pi to detect the light in a room, and if the lights are off, then that would turn off the computer.
After completing our initial goal, we decided to challenge ourselves to do the opposite. If it can turn off the computer when the lights are off then we had wanted it to also turn on when the lights went back on. 
Methodology
We decided to use the following tools to use our program : a raspberry pi, a light sensor, and a desktop computer. When the light sensor sensed that the lights were off, it would notify the raspberry pi, which would notify the desktop and then shut off the computer. 

For our hardware, we opted to use a light sensor module instead of a breadboard, as it was more affordable and simpler for us to do so. This specific sensor detects the ambiance of its surroundings. We also required female to female wires to properly connect the light sensor to the raspberry pi. These wires connected the pins on the light sensor to the pins on the raspberry pi. More specifically, it was connected to the 3.3V, GND, and GPIO 4 pins on the raspberry pi. To connect the raspberry pi to the internet, we opted to use an ethernet cable, as this provides a stable source of internet, and avoids having to bypass internet security measures by connecting to a machine that is already connected to the internet, or connecting directly to the router. 
We decided to use python for our code, as it gives a simple coding scheme and easy library access. The following is the code used to add functionality to the Raspberry Pi:

Code Explanation:
In order to add functionality, we had to use four imports: GPIO, time, paramiko, and wakeonlan.
GPIO was used to read in the binary data that the light sensor would produce. The sensor is used to detect the brightness of a room, and then sends a signal based on if the brightness is higher or lower than a certain threshold[4]. In this case, if the brightness was high, that meant that it detected light, and would send a 0. If the brightness was below a certain threshold, then the sensor would send a 1 to indicate that the lights were off. The device would also send a physical indicator. On the sensor, two lights were present. If the brightness indicates that the lights were likely on, both lights would turn on. 
Conversely, if it detected that the brightness was low, it would show one light. This feature made it easier to test our software and ensure that the light sensor was not only working as intended but also communicating with our software properly.
The time import was used to buffer commands, as we were worried that suddenly sending shutdown and wake commands to the computer might impact the machine that we were testing our project on. This allowed the system to have a small buffer before it is shut down or woken up.
The paramiko import is used to do shell commands on a device that was accessed via ssh. This was utilized to send commands to the computer when it was ready to shut off when the light source had a low brightness. It was set up on the raspberry pi using a virtual machine, and could access a desktop using an ip address, user name, and password. This would log a user into the machine remotely, and then run the specified command, which in this case would be the shutdown command. 
Alternatively, the wakeonlan imports were used to wake up the computer. This import can be used on computers that support the wake on lan feature, which is a hardware feature that allows computers to be turned on from a network message via a special packet known as a “magic packet”. 
This can work when the computer is in a low power state, meaning if the connected computer is in sleep mode or shut down. This feature requires a wired ethernet connection, so that it can directly send a signal to the device it is connected to. We were able to utilize this feature to send a magic packet and wake up the computer even though it is shut down.
Putting this together, we were able to use the GPIO data to detect if the brightness around the pi was above or below a certain threshold, indicating whether the light in the room was on or off. 
Using a while(True) loop, the program would be constantly looking at the light threshold to see whether it should invoke the shutdown function or the wakeup function. The program will do nothing if the input value for brightness didn’t change, preventing the program from constantly trying to shut down or turn on the target device. When the light went below the device’s threshold, then paramiko would ssh into the specified device and run the shell command to shut down the computer. If it was above that threshold, then the program would invoke the wakeup function, sending a magic packet to wake up the specified device. 
This program was able to successfully accomplish our goal of being able to shut down or start up a device using nothing but the lighting of the room.
In order to verify that our program worked correctly, we ran a couple of tests where we manually covered the sensor to simulate a room without lights and exposed it to a flashlight to simulate a lit up room. 
Afterwards, we paid close attention in order to make sure it didn’t shut down unexpectedly. This test confirmed that the signal changes triggered smoothly, and that the GIPO input logic matched the conditions in the room.

Challenges:
Going into the project we thought our workload would come equally from the hardware and the code, but it ended up being almost entirely the code and pi setup that took all the work. 
The wiring and light module connection were both implemented without any issues. 
There were a lot of things that we had to set up in order to get everything working, from a virtual environment, to turning on wakeonlan in the BIOS and ethernet controller of the designated computer, to creating and configuring an openssh server for the windows computer.
When we were initially introducing functionality to the shutdown function, we had wanted to avoid using paramiko, which requires using ssh to gain access to the machine to shut it down. 
More specifically, we wanted to avoid using a setup that requires a password, partially because it requires the use of sensitive information on the computer. 
We attempted to do this by experimenting with setting up a public and private key so that the raspberry pi would have automatic access to the computer. At first, we were able to set up the keys on the pi, but still had trouble getting it to connect properly on the intended machine. 
After many attempts and failures, we eventually opted to switch to using paramiko instead, as it felt like it would be the simpler solution. Setting up paramiko also came with its own challenges, as we weren’t able to easily set it up on the raspberry pi. 
This led us to having to use a virtual environment to be able to run paramiko properly. However, we were able to eventually and effectively set up the paramiko import and properly ssh into the target device.
While our program can successfully do what we want it to, we also think it is important to consider some of the shortcomings and limitations of the device. 
Firstly, the light sensor we used is based off of the brightness level of the area around it. This means that if a light source is weak, the sensor may falsely flag it as the lights being off when they are actually on. There could also be a risk of the opposite happening if the device is being tested during the day in a bright room, causing it to falsely flag that the lights are on. 
This could lead to the issue of a computer shutting off or on when it wasn’t wanted. This could be especially problematic if the user was running something important on their computer, like writing a document that doesn’t automatically save. The program was also specifically created for a windows computer, so future testing and functionality would need to be added if we were to use this on other devices. 
If we wanted to further expand this project, we could experiment further with different light detectors, different brightness levels, or different types of machines to ssh into. We could also consider other factors that could add conditions to the activation of the device, such as CPU usage, time of day, or other factors that may indicate that the user is not currently using their PC.

Conclusions:
While we wanted to utilize our project to eliminate wasted energy consumed by computers, we still have to take into account that even when a computer is “shut off” it will still consume a small amount of energy. 
After all, if it was consuming no energy at all, then it wouldn’t be receptive to the magic packets used for our wake up calls. The only way to reach zero energy consumption would be to unplug the computer completely, or turn off its power source. Even so, there is less energy consumed when a computer is set to shut off then sleep, so our project would help reduce energy use. 
We were able to complete our goal, and address our problem properly while doing so.
This project gave us the opportunity to combine something we are comfortable with, software, with something we are not as used to, hardware components. Working on this project gave us a stronger perspective on what hardware components need to do in order to allow software to work properly. 
It also gave us a stronger idea on some of the built in systems that computers come with, and how they can be used to interact with each other, such as systems we wouldn’t normally use like wake on lan. Not only did this project give us the chance to work to solve a problem, but also to facilitate hardware and software interactions.

Bibliography:
Aaron Weiss. 2007. Can the PC go green? netWorker 11, 2 (June 2007), 18–25. https://doi.org/10.1145/1268577.1268578
Puca, Antonio, et al. "Energy and eMergy assessment of the production and operation of a personal computer." Resources, Conservation and Recycling 116 (2017): 124-136
D. Korn, R. Huang, D. Beavers, T. Bolioli and M. Walker, "Power management of computers," IEEE International Symposium on Electronics and the Environment, 2004. Conference Record. 2004, Scottsdale, AZ, USA, 2004, pp. 128-131, doi: 10.1109/ISEE.2004.1299701. 
“Using Light Sensor Module with Raspberry Pi.” UUGear, www.uugear.com/portfolio/using-light-sensor-module-with-raspberry-pi/. 
