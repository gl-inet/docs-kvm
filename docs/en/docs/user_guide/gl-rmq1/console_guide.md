# Comet Q (GL-RMQ1) Console Guide {#comet-q-gl-rmq1-console-guide}

**Note**: If you experience issues when using Comet Q, refer to the [Frequently Asked Questions about Comet Q](faqs.md) for feature limitations and troubleshooting.

---

## Session {#session}

On the console, navigate to **Session**. The settings page includes four sections: 

- [Video](#video)
- [Audio](#audio)
- [Keyboard](#keyboard)
- [Mouse](#mouse)

### Video {#video}

You can customize video settings on the console, such as EDID, video quality, video transmission and screen orientation.

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type**: Select your controlled device type. 

    The system automatically applies the recommended mouse mode and EDID settings to deliver the best display aspect ratio and control accuracy. Switch this option if the device is not recognized correctly or you need to use a custom type.

- **EDID**: Short for Extended Display Identification Data, it automatically matches the optimal display parameters.

    The default setting applies to most scenarios and generally does not need to be modified. See [here](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"} for details. If the screen does not refresh after EDID adjustment, restart the controlled device.

- **Transfer**: Switch the video transmission method between WebRTC and Direct. WebRTC provides smooth video and stable audio. Direct offers low latency and lossless video but does not support audio transmission.

- **Quality**: Adjust the video quality to Low/Medium/High/Ultra-high/Lossless according to your network environment and resolution requirements.

- **Orientation**: Adjust the console's rotation angle to 0°/90°/180°/270°.

- **View**: This setting determines screen scaling when resizing the browser window. Available options: Adaptive, Best Picture Quality, Original Pixel.

### Audio {#audio}

You can adjust the audio settings for the controlled device.

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker**: Control audio output from the controlled device (e.g., system sounds, video audio).

- **Microphone**: Transmit local audio (e.g., your voice) from the controlling device to the remote end. It supports one-click mute, and a long-press shortcut to activate the microphone (i.e., Press To Speak).

    **Note**: The shortcut must be manually configured in [Settings](#usb-devices) prior to use.

### Keyboard {#keyboard}

The Keyboard allows you to configure settings for keyboard use on the controlled device.

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: i.e. Release keys immediately. Each key press is sent as a single quick press-and-release action, preventing stuck keys or unintended repeated input during remote control.

- **Show Virtual Keyboard**: Show and use the virtual keyboard on the console.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: This feature swaps the Cmd and Ctrl keys to ensure keyboard compatibility across different operating systems.

### Mouse {#mouse}

You can adjust the mouse settings for a better experience on the controlled device.

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor**: Display the mouse cursor of the current device on the screen.

- **Mouse Jiggle**: The Mouse Jiggle feature simulates subtle, periodic mouse movements to prevent the controlled device from going to sleep due to prolonged inactivity, such as during remote meetings and server management.

- **Scroll Rate**: It refers to the speed at which the mouse wheel scrolls or the number of lines/units scrolled per wheel rotation, affecting how quickly content moves on the remote.

- **Scroll Direction**: It determines whether scrolling the mouse wheel up/down moves content on the remote screen in the same direction (natural scrolling) or the opposite direction (traditional scrolling). 

    Four direction modes are available: Standard, Vertical Invert, Horizontal Invert, and Both Invert.  

- **Mouse Mode**: Allows switching between Absolute Mode and Relative Mode to ensure smooth and accurate cursor control in different remote control scenarios.

    !!! note "What's the difference between Absolute Mode and Relative Mode?"

        - **Relative Mode**: The mouse position is calculated based on movement rather than fixed screen coordinates. You must click inside the remote window to control the mouse. The cursor is locked within the remote screen and cannot move out smoothly. This mode provides better compatibility with BIOS, old systems, and embedded devices.

        - **Absolute Mode**: The mouse position corresponds to exact screen coordinates. The remote cursor follows the local one smoothly and accurately, allowing seamless movement between your local screen and the remote screen. It is ideal for daily desktop control and precise operations, though a slight delay may occur due to network transmission.

        In short, use Absolute for smooth daily control; use Relative for BIOS access, some older devices that do not support absolute positioning, or to avoid accidental cursor movement.

- **Relative Sensitivity**: It is available when the Mouse Mode is Relative.

- **Primary Button**: Select the left or right button as the primary click. This feature was introduced in firmware v1.10.1 for Comet Q.

## Toolbox {#toolbox}

On the console, navigate to **Toolbox**. The toolbox page includes five sections: 

- [Clipboard](#clipboard)
- [OCR](#ocr)
- [Shortcut](#shortcut)
- [Wake on Lan](#wake-on-lan)
- [Terminal](#terminal)

### Clipboard {#clipboard}

The clipboard allows you to easily paste text from the controlling device to the controlled device, without the need to transfer files.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR (Optical Character Recognition) allows you to select an area on the remote screen and extract text from it easily. This feature was introduced in firmware v1.10.1 for Comet Q.

To use it, click the downward arrow to select your preferred recognition language, such as Chinese, English, or bilingual (Zh/En).

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

Next, click **Capture** and the remote screen will dim. Draw a box around the text you want to extract, and the system will identify it automatically. You can then copy the recognized text as needed. 

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

With this feature, you can easily capture text from the remote screen (i.e., the controlled device) and copy it to the local controlling device.

### Shortcut {#shortcut}

Shortcut lets you perform actions faster without using the virtual keyboard, helping you work more efficiently and save time on daily tasks. You can find some common shortcuts here.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

Click **Modify** to adjust the shortcut options as needed.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}  

### Wake-on-Lan {#wake-on-lan}

Wake-on-Lan (WOL) is a technology that allows the controlled device to be remotely powered on or awakened from a low-power state.

Click **Add Device** and choose a device from the same LAN.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

If the device you want to add is not in the list, click **Add Manually** and enter the device name and MAC address.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### Terminal {#terminal}

You can access Comet Q's terminal to perform advanced settings. Click **Access**.

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

You will be redirected to the GLKVM terminal.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## Virtual Media {#virtual-media}

On the console, navigate to **Virtual Media**. Comet Q can emulate a read-write USB drive, allowing you to share and manage files between the controlling device and the controlled device.

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### File Sharing {#file-sharing}

**To share files from the controlling device to the controlled one, follow the steps below.**

1. Drag or click the box to upload files from your controlling device or upload from URL. 

    Once uploaded, the files will be displayed as follows.

    ![file-sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. Click **Mount To Remote** -> **File Sharing**. 

    ![file-sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. A window will pop up on the console, indicating the file sharing steps, as shown below.
    
    ![file-sharing3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. Wait a second, and a drive named **"GLKVM"** may pop up on the screen automatically. You will then see the files you previously uploaded from the controlling device to Comet Q have been shared to the controlled device. Now you can view, move or delete the files in this drive on the controlled device.

    ![file-sharing4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Tips**: If the drive does not pop up automatically, go to **This PC** of your controlled device. 

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}
    
    Then find a drive named **GLKVM**. Now you can view, move or delete the files in this drive.

5. If you want to stop the sharing, click **Virtual Media** in the toolbar and click **Stop Sharing**.

    ![stop sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**To share files from the controlled device to the controlling one, follow the steps below.**

1. On the controlled device, move or copy the files you want to share into the drive **GLKVM**. 

    For example, a PDF file named "gl-rm10_datasheet" has been moved from the controlled device's Desktop to the drive **GLKVM**. 

    ![file-sharing5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}
    
2. Return to Comet Q's console, click **Virtual Media** in the toolbar and click **Stop Sharing**.

    ![stop sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}
    
3. This file will then be displayed under the **Virtual Media**, as shown below. Now you can download this file from Comet Q to your controlling device.

    ![file sharing6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### Format Disk {#format-disk}

You can format the disk or disable the virtual media with one click.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: Erase all data on the disk and reinitialize its file system structure.

- **Disable**: Disabling Virtual Media will immediately reboot the KVM device.

## Apps Center {#apps-center}

On the console, navigate to **Apps Center**. The integrated applications can be found here.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} is a WireGuard-based mesh VPN service that builds encrypted peer-to-peer private networks across devices without port forwarding or complex firewall setup.

Comet Q integrates with Tailscale, allowing you to access it remotely through the Tailscale virtual network.

Simply bind Comet Q and your controlling device to the same Tailscale account, then you can remotely access your Comet Q by entering its **Tailscale virtual IP** into a web browser on the controlling device, without installing the GLKVM app. See [here](../../faq/remote_access_via_tailscale.md){target="_blank"} for details.

After binding, the console displays the linked Tailscale account and unlocks advanced features including Exit Node and Subnet Routes.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} creates encrypted overlay virtual networks to connect scattered devices globally as if they are inside the same local area network.

Comet Q integrates with ZeroTier, allowing you to access it remotely through the ZeroTier virtual network.

Simply join Comet Q and your controlling device to the same ZeroTier network, then you can remotely access your Comet Q by entering its **ZeroTier IP** in a web browser on the controlling device, without installing the GLKVM app. See [here](../../faq/remote_access_via_zerotier.md){target="_blank"} for details.

After binding, the console displays the ZeroTier Network ID and Virtual IP.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} is an open-source zero trust networking platform that lets you build secure private networks for home and business use. As a WireGuard®-based overlay network, NetBird enables secure access to your devices anytime and anywhere.

Comet Q integrates with NetBird, allowing you to remotely access it through the NetBird virtual network. This feature was introduced in firmware v1.10.1 for Comet Q. 

Simply bind Comet Q and your controlling device to the same NetBird account, then you can remotely access your Comet Q by entering its **NetBird virtual IP** into a web browser on the controlling device, without installing the GLKVM app. See [here](../../faq/remote_access_via_netbird.md){target="_blank"} for details.

After binding, the console displays the NetBird Virtual IP.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## Help {#help}

On the console, navigate to **Help**. Here you can find more information about GL.iNet KVM and help documentation, as well as export logs for troubleshooting.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## Toolbar {#toolbar}

On the console, navigate to the top right corner to access the following tools:

- [Collapse Toolbar](#collapse)
- [Fullscreen](#fullscreen)
- [Upgrade](#upgrade)
- [Connection Stats](#connection-stats)
- [Cloud Service](#cloud-service)
- [Logout](#logout)

### Collapse {#collapse}

Click the upward arrow icon in the top right corner to collapse the toolbar.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

When the toolbar is collapsed, click the downward arrow icon at the top to expand it.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### Fullscreen {#fullscreen}

Click the fullscreen icon (square-shaped) in the upper right corner to switch to fullscreen mode.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

To exit fullscreen, press and hold the **Esc** key, or click the exit fullscreen icon (grid-shaped) in the upper right corner. 

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### Upgrade {#upgrade}

Click the firmware version in the upper right corner to check for updates.

![firmware upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

In the pop-up window, you can perform an online upgrade if newer firmware is available. Alternatively, download the latest firmware from the [Firmware Download Center](https://dl.gl-inet.com/kvm){target="_blank"} and perform a local upgrade as needed.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### Connection Stats {#connection-stats}

The Connection Stats contains a Data Dashboard, which monitors latency, jitter, and other real-time metrics.

Click the List icon to display the device status and real-time data.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

Click the chart icon to view statistical data, including network latency, network jitter, packet loss rate, real-time frame rate, and playback delay.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### Cloud Service {#cloud-service}

GL.iNet KVM Cloud allows you to access the controlled device remotely. See [here](../../faq/remote_access_via_cloud.md){target="_blank"} for details.

Once your Comet Q is bound to the Cloud, the console will display the cloud status as follows.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### Logout {#logout}

To log out, click the Logout icon.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## Settings {#settings}

On the console, click the Settings icon in the navigation bar to open the following Settings page. This feature was introduced in firmware v1.10.1. 

- [USB Devices](#usb-devices)
- [Preferences](#preferences)
- [Network](#network)
- [Security](#security)
- [Cloud](#cloud)
- [System](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### USB Devices {#usb-devices}

The USB Device provides centralized management for all USB emulation devices. From this page, you can toggle virtual peripherals on or off for better compatibility with the controlled host.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**
        
    When the microphone is muted, you can click Settings to customize shortcuts based on your usage habits. Press and hold the assigned shortcut key to start speaking; releasing it will mute the microphone again.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    Customize or modify the KVM's identity recognized by the controlled device. Note that EDID and device identification remain synchronized. Changing either one will automatically update the other to ensure correct device recognition.

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### Preferences {#preferences}

The Preferences provides management of Layout Preferences, System Settings, and Device Screen settings.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: You can choose whether to show the toolbar in fullscreen mode and the status bar in window mode as needed.

- **System Settings**: To customize System Settings, select the browser Tab Title, Language (Chinese, English, or Japanese), Color Mode (Light or Dark), and Timezone based on your region.

- **Device Screen**: You can manage and preview the device screen. Available settings include the Time Format and Wallpaper.

### Network {#network}

You can check and modify Comet Q's network details, such as Hostname and IP address.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: You can modify the device hostname directly on the console.

- **Wireless**: When Comet Q connects to a Wi-Fi network, its IP address, gateway, and MAC address will be displayed here.

    To connect to a different Wi-Fi network, you can click **Switch Network** and select a network from the available network list, or click **Join other network** to enter the network details manually.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    You can also use **Preset Wi-Fi** to save a network in advance. Enter its SSID, select the security type, enter the password if required, and click **Save**.
    
    **Note**: Only one network can be preset. When the device detects the preset Wi-Fi, it will connect to it first.

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### Security {#security}

The security allows you to change admin password, enable two-factor authentication, and customize TLS certificate. 

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- Change Admin Password

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: Enable two-factor authentication to protect your account.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- TLS Certificate

    The system will use the pre-installed default certificate for browser access. If you want to customize the TLS certificate for web browser access, click **Custom** under TLS Certificate, then upload your **certificate file & private key file**.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650} 

### Cloud {#cloud}

The Cloud allows you to remotely access and manage your device through cloud services.

You can bind your device to the Cloud directly via a URL. **More Settings** provides Bind With Code and Download App, with Disable available if needed.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"} 

Once your device is successfully bound, you can view the bound cloud account information. Click **Access Cloud** to manage Devices or click **More Settings** to disable or unbind as needed. 

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"} 

Alternatively, you can also perform the above management operations via Cloud Service on the top toolbar.

### System {#system}

In the System settings, you can configure the following:

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"} 

- **System**: Click **Reboot** to restart the device, or click **Reset** to clear the current device configuration and set up the device again.

- **Upgrade**: You can enable Beta Center to receive beta firmware updates, or use Local Upgrade to manually install from a local file.
  
    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434} 

- **Help & Support**: Export Log Files allows you to save device runtime logs for troubleshooting and after-sales support. Help Document provides access to user guides, FAQs, and troubleshooting documentation.
