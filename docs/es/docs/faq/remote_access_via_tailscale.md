# Cómo acceder al KVM de forma remota mediante Tailscale {#how-to-access-kvm-remotely-via-tailscale}

Los KVM GL.iNet integran Tailscale para vincularse a su red virtual y permitir el acceso remoto sin instalar la aplicación GLKVM ni utilizar el servicio de nube. Resulta especialmente útil si el dispositivo de control no utiliza Windows, macOS, Android o iOS y no puede instalar la aplicación GLKVM, o si prefiere no utilizar la aplicación ni el servicio de nube.

Siga estos pasos para acceder de forma remota al KVM GL.iNet mediante Tailscale.

## Vincular el KVM a Tailscale {#bind-kvm-to-tailscale}

**Antes de empezar, conecte el KVM y el dispositivo de control a la misma red local.**

1. Abra un navegador en el dispositivo de control. Se recomienda Chrome o Edge para una mayor compatibilidad.

2. Acceda de forma local a la consola KVM mediante su dominio o dirección IP. En este ejemplo se utiliza el dominio predeterminado.

    Introduzca `glkvm.local` en la barra de direcciones. Se abrirá la página de inicio de sesión de GLKVM. Introduzca la contraseña de administrador.

    ![Acceso local mediante el dominio](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Vaya a **Apps Center** -> **Tailscale**. Active Tailscale y haga clic en **Bind Device**.

    ![Activar Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Se abrirá la página de inicio de sesión de Tailscale. Introduzca su correo electrónico para iniciar sesión.

    ![Iniciar sesión en Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. La página indicará que va a conectar el dispositivo glkvm a su tailnet. Haga clic en **Connect**.

    ![Conectar el KVM a la tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    El KVM quedará vinculado a su tailnet.

    ![KVM vinculado](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Se abrirá la consola de Tailscale, donde aparecerá un dispositivo llamado **glkvm** en **Machines**.

    ![Consola de Tailscale con el KVM](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Vincular el dispositivo de control {#bind-the-controlling-device}

Este ejemplo muestra cómo vincular un portátil Windows, que actuará como dispositivo de control, a la red Tailscale.

1. Instale Tailscale en el portátil desde [aquí](https://tailscale.com/download){target="_blank"}.

2. Ejecute Tailscale en el portátil e inicie sesión con el mismo correo electrónico.

    ![Iniciar sesión en Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. La página indicará que va a conectar el portátil, es decir, el dispositivo de control, a su tailnet. Haga clic en **Connect**.

    ![Conectar el equipo a la tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    El portátil quedará vinculado a su tailnet.

    ![Portátil vinculado](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Se abrirá la consola de Tailscale, donde el dispositivo de control también aparecerá en **Machines**.

    ![Consola de Tailscale con ambos dispositivos](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Acceso remoto mediante Tailscale {#remote-access-via-tailscale}

En la consola de Tailscale, haga clic en **Address** del dispositivo glkvm; en este ejemplo es `100.104.185.26`.

![Obtener la IP virtual](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Aparecerán cuatro valores:

- glkvm: nombre del dispositivo.
- glkvm.tail1fd0.ts.net: dominio asignado por Tailscale.
- fd7a:115c:a1e0:301:b92f: IPv6 virtual.
- 100.104.185.26: IPv4 virtual.

Tailscale los asigna para identificar el dispositivo y permitir la comunicación por la red virtual. Puede acceder al KVM de forma remota mediante el dominio asignado por Tailscale, la IPv4 virtual o la IPv6 virtual.

A continuación se utiliza la IPv4 virtual como ejemplo.

1. Copie la dirección IPv4 virtual del KVM.

2. Abra una nueva pestaña y pegue la IP en la barra de direcciones.

    ![Acceder a la IP virtual](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Puede aparecer una advertencia de privacidad. [¿Por qué aparece esta advertencia?](privacy_error_from_your_browser.md){target="_blank"}

    ![Advertencia de privacidad](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Haga clic en **Advanced** y después en **Proceed to 100.104.185.26**. Se abrirá la página de inicio de sesión de GLKVM.

    ![Continuar al KVM](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Introduzca la contraseña de administrador. Ya puede acceder al KVM GL.iNet y al dispositivo controlado mediante la IP virtual de Tailscale.

    ![Acceso remoto establecido](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Configurar el KVM como nodo de salida {#set-up-kvm-as-an-exit-node}

Al acceder al KVM de forma remota mediante Tailscale, también puede configurarlo como **Exit Node** (nodo de salida) para dirigir el tráfico de Internet del dispositivo de control a través de la red del KVM. Esta configuración no es necesaria si solo necesita acceder de forma remota a la consola KVM mediante Tailscale.

Siga los pasos que se indican a continuación para configurar **glkvm** como nodo de salida de Tailscale. En este ejemplo se utiliza un portátil como dispositivo de control.

Antes de empezar, asegúrese de que el KVM y el portátil estén conectados a la misma red Tailscale y de que el KVM tenga conexión a Internet.

1. Inicie sesión en la consola KVM y vaya a **Apps Center** -> **Tailscale**. Marque la casilla **Run** junto a **Exit Node**.

    ![Nodo de salida 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Abra la [consola de administración de Tailscale](https://login.tailscale.com/admin/machines) y localice el KVM en la lista de dispositivos. Debajo de su nombre debería aparecer la etiqueta **Exit Node**.

    ![Nodo de salida 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Haga clic en el icono de tres puntos de la derecha y seleccione **Edit exit node**.

    ![Nodo de salida 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Marque **Allow exit node routing for glkvm** y haga clic en **Save**.

    ![Nodo de salida 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Una vez aplicados los cambios, la etiqueta **Exit Node** situada debajo del nombre del dispositivo **glkvm** se mostrará en azul.

    ![Nodo de salida 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Seleccione glkvm como nodo de salida para el portátil.

    Ejecute Tailscale en el portátil. El icono de Tailscale aparecerá en la bandeja del sistema, en la esquina inferior derecha.

    Haga clic con el botón derecho en el icono, haga clic en **Exit nodes** y seleccione glkvm.

    ![Nodo de salida 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Ahora, todo el tráfico de Internet del portátil pasará por glkvm.

4. Compruebe la conectividad.

    1. En el portátil, abra un navegador y visite [ipcheck.ing](https://ipcheck.ing/) u otro sitio web de consulta de direcciones IP. La página mostrará la dirección IP pública del nodo de salida de Tailscale, lo que confirma que el portátil accede a Internet a través del nodo de salida (glkvm, ubicado en Hong Kong en este ejemplo).

        ![Comprobar la conectividad 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Pulse `Win+R`, escriba `cmd` y pulse Intro para abrir el símbolo del sistema. A continuación, ejecute `tracert google.com` para trazar la ruta hasta Google. En este ejemplo, el primer salto es glkvm, lo que indica que el tráfico de prueba pasa por el KVM que actúa como nodo de salida.

        ![Comprobar la conectividad 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Deje de utilizar el nodo de salida para realizar una prueba comparativa.

        Haga clic con el botón derecho en el icono de Tailscale de la bandeja del sistema, en la esquina inferior derecha, haga clic en **Exit nodes** y seleccione **None** para dejar de utilizar el nodo de salida.

        ![Comprobar la conectividad 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Abra una nueva pestaña del navegador y visite [ipcheck.ing](https://ipcheck.ing/) u otro servicio de consulta de direcciones IP. La página mostrará ahora la dirección IP pública de su conexión local, lo que confirma que el portátil accede a Internet a través de dicha conexión en lugar de utilizar el nodo de salida (Bogotá, en este ejemplo).

        ![Comprobar la conectividad 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Para obtener más información, consulte [Nodos de salida (dirigir todo el tráfico)](https://tailscale.com/docs/features/exit-nodes).

??? note "¿Qué debo hacer si no puedo acceder a Internet después de seleccionar el KVM como nodo de salida?"

    Si los sitios web no se cargan después de seleccionar el KVM como nodo de salida, puede haber un problema de resolución DNS.

    Abra la aplicación Tailscale en el portátil, vaya a **Settings** y desactive **Tailscale DNS**.

    ![Ajustes de Tailscale 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Intente abrir un sitio web de nuevo. Desactivar **Tailscale DNS** no desactiva el nodo de salida.

## Configurar rutas de subred {#set-up-subnet-routes}

Al acceder al KVM de forma remota mediante Tailscale, también puede activar **Subnet Routes** (rutas de subred) para acceder a otros dispositivos de la red local del KVM, aunque no tengan Tailscale instalado. Esta configuración no es necesaria si solo necesita acceder de forma remota a la consola KVM mediante Tailscale.

En este ejemplo, el KVM está conectado a un router Flint 3 (GL-BE9300) en la subred `192.168.8.0/24`, y se utiliza un portátil como dispositivo de control.

Antes de empezar, asegúrese de que el KVM y el portátil estén conectados a la misma red Tailscale.

1. Inicie sesión en la consola KVM y vaya a **Apps Center** -> **Tailscale**. Marque la casilla **Run** junto a **Subnet Routes**.

    ![Subred 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Compruebe que la subred mostrada coincida con la red local a la que desea acceder (`192.168.8.0/24` en este ejemplo).

2. Abra la [consola de administración de Tailscale](https://login.tailscale.com/admin/machines) y localice el KVM en la lista de dispositivos.

    ![Subred 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Haga clic en el icono de tres puntos de la derecha y seleccione **Edit subnet routes**.

    ![Subred 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Seleccione la subred a la que desea acceder y haga clic en **Save** para autorizarla.

    ![Subred 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Una vez aplicados los cambios, la etiqueta **Subnets** situada debajo del nombre del dispositivo **glkvm** se mostrará en azul.

    ![Subred 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. En el portátil, abra un navegador y visite `http://192.168.8.1`. Si se carga el panel de administración web del Flint 3, habrá accedido al router a través de la ruta de subred del KVM.

    Para acceder a otros dispositivos de la subred anunciada, utilice sus direcciones IP locales y los puertos de servicio correspondientes. Los dispositivos de destino deben permitir el acceso a esos servicios.

    ![Subred 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

¿Tiene más preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [póngase en contacto con nosotros](https://www.gl-inet.com/contacts/){target="_blank"}.
