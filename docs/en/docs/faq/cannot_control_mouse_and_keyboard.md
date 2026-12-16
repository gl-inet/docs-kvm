# What should I do if I cannot control the mouse and keyboard {#what-should-i-do-if-i-cannot-control-the-mouse-and-keyboard}

If you fail to control the mouse and keyboard on the controlled device through KVM even if all cables are properly connected, here are some suggestions.

1. Check the wiring. 

    Taking Comet (GL-RM1) as an example. It has two USB Type-C ports:  

    - The one on the side is labeled "5V 2A" for power input (connecting to a power adapter).  
    - The other on the back has logos for mouse and keyboard, connecting to the controlled device's USB port to receive keyboard and mouse signals. 

    If you mix up these two connections, the KVM device won't start up, and the mouse and keyboard will become unresponsive.
    
    Please check if these two Type-C interfaces are connected correctly.

    ![gl-rm1 ports](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/gl-rm1-ports.png){class="glboxshadow gl-80-desktop"}

2. Check the USB cable. 

    Use the included USB cable. Ensure it connects the controlled device's USB port to the KVM's USB port and supports data transmission.

    Only cables capable of data transfer allow keyboard and mouse control of the remote device.

    Reconnect the USB cable and restart the controlled device.

3. Switch the mouse mode to Relative mode. 

    Log in to your KVM and navigate to **Session** -> **Mouse** (on Comet Q, **Settings** -> **Audio&Keyboard&Mouse**). Set **Mouse Mode** to **Relative** and check whether the problem is resolved.

    ![mouse mode](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/mouse_mode.jpg){class="glboxshadow"}

4. Disable the Virtual Media.

    Log in to your KVM, navigate to Virtual Media, click on the three-dot icon and disable it.

    ![disable virtual media](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/disable_virtual_media.png){class="glboxshadow" width="422"}

    This is because, when virtual media is enabled, KVM can simulate a USB storage drive plugged into the controlled device. However, some devices may disable all USB inputs when they detect an unknown USB storage drive, causing the mouse and keyboard to become unresponsive.

5. Change the device identity.

    Log in to your KVM and navigate to **Settings** -> **USB Devices** -> **Device Identity** (on Comet Q, **Settings** -> **System** -> **Device Identity**). Change the identity that the controlled device recognizes.

    ![change device identity](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/change_device_identity.png){class="glboxshadow"}

6. Upgrade the KVM's firmware to the latest version. [KVM Firmware Download Center](https://dl.gl-inet.com/kvm){target="_blank"}

7. Check the Device Manager on the controlled computer for any malfunctioning drivers.

8. Check if the controlled device is blocked by IT security software.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.