# How to unbrick KVM via U-Boot {#how-to-unbrick-your-kvm-via-u-boot}

If you bricked your KVM due to some DIY projects or flashing a wrong firmware, your KVM may not be able to power up properly. In this case, you can re-install the firmware by using U-Boot failsafe.

**Note:** GL-RMQ1 (Comet Q) does not support firmware flashing via U-Boot. Please unbrick it via USB OTG. See [How to unbrick KVM via USB OTG](../tutorials/how_to_unbrick_kvm_via_usb_otg.md).

## Supported Models {#supported-models}

!!! note "Supported Models"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "Unsupported Models"
    - GL-RMQ1 (Comet Q)

## Preparation {#preparation}

Please prepare the following tools for unbricking.

- A computer or laptop with an Ethernet port. If your computer does not have an ethernet port, an additional USB-Ethernet adapter is required.
- A power adapter (for the KVM)
- A pin (to insert the Reset pinhole)

## Unbrick steps {#unbrick-steps}

To avoid unbrick failure, please follow the steps below strictly.

1. Download firmware from [KVM Firmware Download Center](https://dl.gl-inet.com/kvm){target="_blank"} to your computer.

2. Remove the power of KVM. Connect your computer to the Ethernet port of the KVM.

3. Press and hold the Reset button firmly, **at the same time power on your KVM**.

    Wait for the LED to flash in a regular sequence several times. **Release the Reset button after the flashing pattern changes**. If your KVM has a touchscreen, pay attention to the prompts on the screen and only release the button when prompted to do so.

    !!! note "LED Flashing Patterns by Device Model"

        - **Comet (GL-RM1)**: When holding the Reset button, the blue LED will flash 5 times. Release the Reset button after the 5 flashes, and the blue LED will remain solid.

        - **Comet PoE (GL-RM1PE)**: When holding the Reset button, the blue LED will flash 5 times. Release the Reset button after the 5 flashes, and the blue LED will remain solid.

        - **Comet Pro (GL-RM10)**: Hold the Reset button for about 5 seconds, during which power on your KVM at the same time; pay attention to the prompts on the screen and only release the button when prompted to do so. It will then enter the U-Boot mode.

        - **Comet 5G (GL-RM10RC)**: Hold the Reset button for about 5 seconds, during which power on your KVM at the same time; pay attention to the prompts on the screen and only release the button when prompted to do so. It will then enter the U-Boot mode.

        - **Comet X (GL-RM4PE)**: Hold the Reset button for about 5 seconds, during which power on your KVM at the same time; pay attention to the prompts on the screen and only release the button when prompted to do so. It will then enter the U-Boot mode.

4. Manually set the IP address of your computer to **192.168.1.2**. Please check the step-by-step guide for different operating systems below.

    ??? "Windows 7 / Windows 10"

        1. Go to **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**.

        2. Right click **Local Area Connection** -> **Properties**.

        3. Click **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**.

        4. Set the **IP address** to `192.168.1.2` manually.

            ![ipv4 properties](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        5. Set the **Subnet mask** to `255.255.255.0`, and the **Default gateway** to `192.168.1.1`.
        
        6. You may leave the **Preferred DNS server** blank. If it is required, set it to `192.168.1.1` or `8.8.8.8`.

        7. Click the **OK** button.

    ??? "Windows 11"

        1. Open Settings.

        2. Click on **Network & Internet**.

        3. Click the **Ethernet** tab.

            ![windows 11 ethernet](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. Under the "IP assignment" section, click the **Edit** button.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. Select the **Manual** option.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. Turn on the **IPv4 toggle** switch.

        7. Set the static **IP address** to **192.168.1.2**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. Set the **Subnet mask** to **255.255.255.0**, and the **Default gateway** to `192.168.1.1`.
        
        9. You may leave the **Preferred DNS server** blank. If it is required, set it to `192.168.1.1` or `8.8.8.8`.

        10. Click the **Save** button.

    ??? "macOS"

        **Note**: The following steps use the macOS Big Sur 11 interface as an example. For other macOS versions, refer to [Apple Support](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"} and select your macOS version to view the instructions.
    
        1. Click the **Apple** icon in the top left corner of the screen, and select **System Preferences**.

            ![macos system preferences](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. Click **Network**.

            ![macos system preferences network](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. Click **Ethernet** on the left and then click the drop-down box next to **Configure IPv4** and select **Manually**. If you are using a USB Ethernet Adapter, Ethernet may not be found and it may show up as the name of the USB Ethernet Adapter.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. Set the **IPv4 Address** to `192.168.1.2`, **Subnet Mask** to `255.255.255.0`, **Router** to `192.168.1.1`, then click the Apply button in the lower right corner.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        The following steps use Ubuntu 24.04 LTS Desktop as an example.

        1. Open **Settings** -> **Network**, then click the gear icon next to the **Wired** connection.

            ![linux ip manually 1](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Select the **IPv4** tab and set **IPv4 Method** to **Manual**. Under **Addresses**, set the **Address** to `192.168.1.2` and **Netmask** to `255.255.255.0`.
            
            ![linux ip manually 2](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Click **Apply**, then toggle the wired connection off and back on for the changes to take effect.

5. Use browser to visit **http://192.168.1.1**. This is the U-Boot Web UI.

    ![Uboot web ui](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note
    
        - If you fail to access the U-Boot Web UI, check if you have any VPN or proxy software running on your computer. Disable VPN or proxy software if any.
        
        - The U-Boot Web UI above may not be exactly the same as what you see, because the U-Boot version is different for different production dates. For security reasons, we currently do not provide separate U-Boot upgrades.

6. Click **Choose file** and select the firmware file. Then click **Update firmware** button.

7. Wait for about 3 minutes. **Do NOT power off your KVM when updating.** KVM will automatically restart after successful firmware flashing.

8. Revert the computer IP settings you did in step 4.

9. Unplug the Ethernet cable between your computer and the KVM, then connect your KVM to a network source (e.g. a router or a network switch) via this Ethernet cable or Wi-Fi.

    Wait for about 1 minute to allow the KVM to obtain Internet access. You will then be able to access your KVM again.

    **Note:** Configurations are typically retained. However, they will be reverted to default if a configuration error caused the system failure that required recovery.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
