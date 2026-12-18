# How to access KVM remotely via Tailscale {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM integrates Tailscale, allowing you to bind it to the Tailscale virtual network for remote access — no need to install the GLKVM app or use the cloud service. This is particularly useful when your controlling device does not run Windows, macOS, Android, or iOS (and thus cannot install the GLKVM app), or when you do not want to use the GLKVM app or cloud service.

Follow these steps to remotely access your GL.iNet KVM via Tailscale.

## Bind KVM to Tailscale {#bind-kvm-to-tailscale}

**Before you begin, connect your KVM and the controlling device to the same local network.**

1. Open a browser on the controlling device. Chrome or Edge is recommended for better compatibility.
    
2. Log in to your KVM console locally using its domain or IP address. Here we use the default domain as an example.

    Enter `glkvm.local` in the address bar. You will be directed to the GLKVM login page. Enter your admin password.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. After logging in, go to **Apps Center** -> **Tailscale**. Enable Tailscale and click **Bind Device**.

    ![enable tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. You will be directed to the Tailscale login page. Enter your email to log in.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. After logging in, the page prompts that you are about to connect the device glkvm to your Tailnet. Click **Connect**.

    ![connect kvm to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Your KVM device will then be bound to your tailnet successfully. 

    ![bind kvm successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}
    
6. You will be redirected to your Tailscale console, where a device labeled **glkvm** is displayed under **Machines**.

    ![tailscale console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Bind the controlling device {#bind-the-controlling-device}

The example below demonstrates how to bind a Windows laptop (as the controlling device) to the Tailscale network.

1. Install Tailscale on your laptop from [here](https://tailscale.com/download){target="_blank"}.

2. Run Tailscale on the laptop and log in with the same email.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. After logging in, the page prompts that you are about to connect the laptop (i.e. the controlling device) to your Tailnet. Click **Connect**.

    ![connect pc to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Your laptop will then be bound to your tailnet successfully. 

    ![bind pc successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. You will be redirected to your Tailscale console, where the controlling device is also displayed under **Machines**.

    ![tailscale console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Remote access via Tailscale {#remote-access-via-tailscale}

In the Tailscale console, click the glkvm's **Address** (`100.104.185.26` in this example).

![get virtual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

You will see four values:

- glkvm (device name)
- glkvm.tail1fd0.ts.net (Tailscale-assigned domain)
- fd7a:115c:a1e0:301:b92f (virtual IPv6)
- 100.104.185.26 (virtual IPv4). 

They are allocated by Tailscale for device identification and virtual network communication. You can remotely access your KVM device using the Tailscale-assigned domain, virtual IPv4 and virtual IPv6.

Take the virtual IPv4 as an example.

1. Copy the virtual IPv4 address of your KVM device. 

2. Open a new tab and paste the IP address into the address bar.

    ![access virtual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    A privacy error may appear. [Why do I get this privacy error?](privacy_error_from_your_browser.md){target="_blank"}

    ![privacy error](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Click **Advanced**, then **Proceed to 100.104.185.26**. You will be redirected to the GLKVM login page.

    ![proceed](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Enter your admin password to log in. You can now access your GL.iNet KVM and the controlled device via the Tailscale virtual IP.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Set up KVM as an Exit Node {#set-up-kvm-as-an-exit-node}

When accessing your KVM remotely via Tailscale, you can also configure the KVM as an **Exit Node** to route your controlling device's Internet traffic through the KVM's network. Note that this setup is not required if you only need to access the KVM console remotely via Tailscale.

Follow the steps below to set up **glkvm** as a Tailscale exit node. In this example, we use a laptop as the controlling device.

Before you begin, ensure your KVM and laptop are connected to the same Tailscale network, and the KVM is connected to the Internet.

1. Log in to your KVM console and go to **Apps Center** -> **Tailscale**. Select the **Run** checkbox next to **Exit Node**.

    ![exit node 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Open the [Tailscale admin console](https://login.tailscale.com/admin/machines) and locate your KVM device in the machine list. An **Exit Node** label should appear below its name.

    ![exit node 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Click the three-dot icon on the right and select **Edit exit node**. 

    ![exit node 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Select **Allow exit node routing for glkvm**, then click **Save**.

    ![exit node 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Once the changes are applied, the **Exit Node** label below the **glkvm** device name will turn blue.

    ![exit node 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Select glkvm as the exit node for your laptop.

    Run Tailscale on your laptop. The Tailscale icon will appear in the system tray at the bottom right corner.

    Right-click the icon, click **Exit nodes** and select glkvm.

    ![exit node 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Now, all Internet traffic from your laptop will pass through glkvm.

4. Test connectivity.

    1. On your laptop, open a web browser and visit [ipcheck.ing](https://ipcheck.ing/) or any other IP lookup website. The page will display the public IP address belonging to your Tailscale exit node, confirming the laptop is accessing the internet via the exit node (glkvm located in Hong Kong, in this example).

        ![test connectivity 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}
    
    2. Press `Win+R`, type `cmd`, and press Enter to open Command Prompt. Then run `tracert google.com` to trace the route to Google. In this example, the first hop is glkvm, indicating that the test traffic passes through the KVM exit node.

        ![test connectivity 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Disconnect the exit node for a comparative test.

        Right-click the Tailscale icon in the system tray at the bottom-right corner, click **Exit nodes** and select **None** to stop using the exit node.

        ![test connectivity 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Open a new browser tab and visit [ipcheck.ing](https://ipcheck.ing/) or any IP lookup service. The page will now show your local public IP address, confirming that your laptop is accessing the Internet through your local connection instead (Bogotá, in this example).

        ![test connectivity 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

For more information, you can refer to [Exit Nodes (route all traffic)](https://tailscale.com/docs/features/exit-nodes).

??? note "What should I do if I cannot access the Internet after selecting KVM as the exit node?"

    If websites fail to load after you select your KVM as the exit node, there may be a DNS resolution issue. 
    
    You can open the Tailscale App on the laptop, go to **Settings**, and disable **Tailscale DNS**.

    ![tailscale settings](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Try opening a website again. Disabling **Tailscale DNS** does not disable the exit node.

## Set up Subnet Routes {#set-up-subnet-routes}

When accessing your KVM remotely via Tailscale, you can also enable **Subnet Routes** to access other devices on the KVM's local network, even if they do not have Tailscale installed. Note that this setup is not required if you only need to access the KVM console remotely via Tailscale.

In this example, the KVM is connected to a Flint 3 (GL-BE9300) router on the `192.168.8.0/24` subnet, and we use a laptop as the controlling device.

Before you begin, ensure your KVM and laptop are connected to the same Tailscale network.

1. Log in to your KVM console and go to **Apps Center** -> **Tailscale**. Select the **Run** checkbox next to **Subnet Routes**.

    ![subnet 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Check that the displayed subnet matches the local network you want to access (`192.168.8.0/24` in this example).

2. Open the [Tailscale admin console](https://login.tailscale.com/admin/machines) and locate your KVM in the machine list. 

    ![subnet 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Click the three-dot icon on the right and select **Edit subnet routes**.

    ![subnet 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Select the subnet you want to access, then click **Save** to approve it.

    ![subnet 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Once the changes are applied, the **Subnets** label below the **glkvm** device name will turn blue.

    ![subnet 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. On your laptop, open a web browser and visit `http://192.168.8.1`. If the Flint 3 web Admin Panel loads, you have successfully accessed the router through the KVM's subnet route.

    To access other devices on the advertised subnet, use their local IP addresses and the appropriate service ports. The target devices must allow access to those services.

    ![subnet 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.