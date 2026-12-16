# How to set EDID for GL.iNet KVM {#how-to-set-edid-for-glinet-kvm}

## What is EDID {#what-is-edid}

EDID, i.e. Extended Display Identification Data, is a standard data format formulated by the Video Electronics Standards Association (VESA). It is stored in the non-volatile memory of the display and contains key information of the display such as the manufacturer, maximum resolution, refresh rate, etc. Devices like computers can automatically adjust the parameters of the output signal by reading the EDID to ensure that the display shows images in the best state.

Generally speaking, when devices such as computers, laptops, and game consoles are connected to a display, they will automatically read the EDID to set appropriate display parameters, avoiding problems such as blurry images and flickering, and providing users with a clear and stable visual experience.

The EDID settings in GL.iNet KVM aims to automatically match the optimal parameters of the display. When a GL.iNet KVM is connected to the controlled device, it can automatically adjust the display output to present the best picture by reading the EDID of the display. 

## Preset EDID {#preset-edid}

On the GL.iNet KVM console, navigate to **Session** -> **Video** -> **EDID** (on Comet Q, **Settings** -> **Video** -> **EDID**). There are some preset EDID settings.

![edid preset](https://static.gl-inet.com/docs/kvm/tutorials/edid/edid_preset.png){class="glboxshadow"}

**The default EDID of GL.iNet KVM is already suitable for most scenarios and usually does not need to be modified**.

In case of special situations, such as to configure UEFI/BIOS or customize the resolution/refresh rate, you can select a preset value, e.g., 1920×1280/AUO/60HZ.

## Custom EDID {#custom-edid}

If you can't find a suitable EDID code, you may refer to [this link](https://github.com/linuxhw/EDID){target="_blank"} or steps below to customize EDID configuration.

!!! Tip

    Finding an EDID that exactly matches your desired resolution and refresh rate can be challenging. You can use EDID editing tools such as **RTDtool** or **EEditZ** to modify an existing EDID to meet your specific needs.

1. Find a suitable EDID [here](https://github.com/linuxhw/EDID){target="_blank"} and copy it.

2. Log in to the GL.iNet KVM console and navigate to **Session** -> **Video** -> **EDID** (on Comet Q, **Settings** -> **Video** -> **EDID**). Switch to **Customize** mode, paste the parameters to the input box, and click **Set Custom** to apply the settings.

    ![edid customize](https://static.gl-inet.com/docs/kvm/tutorials/edid/edid_customize.png){class="glboxshadow"}

!!! Note

    1. The resolution shall not exceed 3840×2160@30Hz. 
    2. The maximum supported refresh rate is 120Hz at 1920×1080. To use this mode, manually set the refresh rate to 120Hz on the controlled system. For resolutions higher than 1920×1080, a frame rate of 60 FPS or lower is recommended.
    3. Avoid including interlaced resolutions, otherwise it will cause the image to display abnormally.
    4. The input EDID code block shall not exceed two.
    5. Basic audio support is required. Otherwise the sound card may not be selectable in the controlled device, resulting in no sound. 

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
