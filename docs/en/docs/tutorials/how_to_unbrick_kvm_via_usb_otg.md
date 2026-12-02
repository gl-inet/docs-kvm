# How to unbrick KVM via USB OTG {#how-to-unbrick-kvm-via-usb-otg}

This tutorial explains how to unbrick a GL.iNet KVM device using USB OTG. This method is suitable for situations where the KVM device is bricked and cannot be restored via a standard firmware update or U-Boot safe mode.

**Note:** This method only applies to GL-RMQ1 (Comet Q). For other KVM models, please unbrick them via U-Boot. See [How to unbrick KVM via U-Boot](../faq/how_to_unbrick_kvm_via_u-boot.md).

## Supported Models {#supported-models}

!!! note "Supported Models"
    - GL-RMQ1 (Comet Q)

!!! note "Unsupported Models"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

## Preparation {#preparation}

Please prepare the following tools for unbricking.

- A computer or laptop that supports USB OTG. The operating system can be Windows, macOS, or Ubuntu.
- A pin (to insert the Reset pinhole)

**Note**:

- Do not connect the GL-RMQ1 to a power adapter via its built-in USB-C cable.
  
- Before flashing the firmware, back up the `factory` partition to preserve device-specific data (such as the MAC address and certificate). If the Web UI remains accessible, please navigate to **Toolbox** -> **Terminal**, click **Access** and run the following command:

      ```
      dd if=/dev/mtd6 of=/userdata/media/factory.bin
      ```
      
      The backup file will appear in **Virtual Media** and can be downloaded to your local computer.

- During the recovery process, do not disconnect the USB-C cable between the GL-RMQ1 and the computer; otherwise, the device may be damaged.

## Unbrick Steps {#unbrick-steps}

### Windows {#windows}

1. Download the U-Boot firmware for your GL-RMQ1 to your computer from [here](https://dl.gl-inet.com/kvm/rmq1/stable) (select **DOWNLOAD FOR USB OTG**).

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

2. Install the USB drivers:

      1. Download the driver package to your computer from [here](https://fw.gl-inet.com/tools/ax/Driver_V1.20.46.1.7z) and extract it to any directory.
      
      2. Double click the `DriverSetup.exe` file to run the installer.

         ![driver-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-1.png){class="glboxshadow"}

         ![driver-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-2.png){class="glboxshadow"}

         ![driver-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-3.png){class="glboxshadow"}

3. Install the AXDL Tool.
  
      1. Download AXDL to your computer from [here](https://fw.gl-inet.com/tools/ax/AXDL_V1.24.22.1.7z) and extract it to an easily accessible directory.
         
      2. Double click the `AXDL.exe` file to run the flashing tool.

         ![axdl-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-1.png){class="glboxshadow"}

4. (Optional) If you want the device to reboot automatically after the flashing, open the AXDL panel and navigate to **Settings** -> **Options**. Enable **Reboot to normal after download** and click **OK**. If this option is not enabled, you must manually reboot the device after the flashing is complete (i.e., unplug and reconnect the power cable).

      ![enable reboot](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/enable_reboot.png){class="glboxshadow"}

5. In the AXDL panel, click `load.axp`, and select the firmware downloaded in Step 1 to upload it.
   
      ![axdl-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-2.png){class="glboxshadow"}

      Click `Start downloading`.

      ![axdl-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-3.png){class="glboxshadow"}

6. Power off your GL-RMQ1. Insert a pin into the RESET pinhole on the bottom, and **keep the button pressed while you connect the GL-RMQ1 to your computer with the included USB-C cable**.

      When `Downloading...` appears in the Status column, release the RESET button.

      ![axdl-4](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-4.png){class="glboxshadow"}

7. Wait until the AXDL tool displays `Passed` to confirm that the flashing process is complete.

      ![axdl-5](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-5.png){class="glboxshadow"}

### macOS / Linux {#macos-linux}

The official AXDL tool is Windows-only. For macOS and Linux, you can use axdl-rs—an open-source, unofficial Axera image downloader written in Rust.

1. Install the Rust toolchain via [rustup](https://rustup.rs/)

2. Download the U-Boot firmware for your GL-RMQ1 to your computer from [here](https://dl.gl-inet.com/kvm/rmq1/stable) (select **DOWNLOAD FOR USB OTG**).

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

3. Clone the source repository and enter its directory. This step is required on both macOS and Linux. Make sure Git is installed, then run:

      ```bash
      git clone https://github.com/gl-inet/axdl-rs.git
      cd axdl-rs
      ```

      Run the remaining commands in this directory.

4. Install platform-specific dependencies:
  
      - **Linux (Debian-based)**

         ```
         sudo apt install -y libudev-dev libusb-1.0-0-dev
         ```
         Configure udev rules to allow regular users to access the device:

         ```
         # Copy the udev rule file to the system directory
         sudo cp 99-axdl.rules /etc/udev/rules.d/

         # Reload udev rules to apply changes
         sudo udevadm control --reload
         ```

         If the user is not in the `plugdev` group, please add them to the group, then re-log in for the changes to take effect.

         ```
         sudo usermod -a -G plugdev $USER
         ```

      - **macOS**

         Install `libusb` via `brew` to enable USB communication with KVM devices:

         ```
         brew install libusb
         ```

5. Build the `axdl-cli` tool on either platform:

      ```bash
      cargo build --bin axdl-cli --package axdl-cli
      ```

6. Enter the following command to flash the firmware. Please replace the ` /path/to/firmware.axp ` with the actual path to your downloaded firmware file.

      ```
      cargo run --bin axdl-cli --package axdl-cli -- --file /path/to/firmware.axp --wait-for-device
      ```

      The tool will display `Waiting for device to be ready` and enter a waiting state.

7. Power off your GL-RMQ1. Insert a pin into the RESET pinhole on the bottom, and **keep the button pressed while you connect the GL-RMQ1 to your computer with the included USB-C cable**.

8. Wait for flashing to finish.

      Once flashing has finished, the terminal should show output similar to the following. Compiler warnings can be safely ignored.

      ```
      $ cargo run --bin axdl-cli --package axdl-cli -- --file glkvm-RMQ1-nand-1.8.1-0518-1779101289.axp --wait-for-device
      warning: `axdl` (lib) generated 6 warnings
         Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.07s
         Running `target/debug/axdl-cli --file glkvm-RMQ1-nand-1.8.1-0518-1779101289.axp --wait-for-device`
      Waiting for the device to be ready
      Loading the AXP image configuration
      Start download
      Handshaking with the device
      Downloading the flash downloaders
      [00:00:03] [############################################################################]
      Downloading the partition table
      Skipping partition: FACTORY (excluded by default)
      Downloading image DDRINIT
      Downloading image UBOOT
      Downloading image LOGO
      Downloading image DTB
      Downloading image KERNEL
      Downloading image RECOVERY
      Downloading image MEDIA
      Downloading image ROOTFS
      [00:00:26] [############################################################################]
      Downloading image SPL
      Done
      ```
      
      The device may not reboot automatically after flashing. If it doesn't, power-cycle the GL-RMQ1 (turn it off and back on) so that it boots into the new firmware.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
