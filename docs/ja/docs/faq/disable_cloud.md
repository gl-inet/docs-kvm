# クラウド サービスを無効にする方法 {#how-to-disable-cloud-service}

GL.iNet KVM クラウド サービスでは、KVM デバイスをクラウド アカウントにバインドしてリモートアクセスできます。

クラウド サービスを使用しない場合は、以下の手順で無効にします。

**注記**：クラウド サービスを無効にすると、クラウド サービスおよび GLKVM アプリ経由のリモートアクセスが利用できなくなります。再度有効にするには、ドメイン名または IP アドレスを使ってローカルで KVM にログインするか、Tailscale 経由でリモートからログインする必要があります。

1. ドメイン名または IP アドレスを使って KVM デバイスにローカルでログインし、右上の **Cloud Service** を開きます。歯車アイコンをクリックし、**Disable** を選択します。

    ![disable cloud](https://static.gl-inet.com/docs/kvm/faq/disable_cloud/disable_cloud_1.png){class="glboxshadow" width="400"}

    **注記**：クラウド経由で KVM にリモートアクセスしている場合、クラウド アイコンは表示されません。クラウドや GLKVM アプリ経由でクラウド サービスをリモートから無効にすることはできません。

2. クラウド サービスを無効にすると、以下のようなページが表示されます。

    ![disable cloud](https://static.gl-inet.com/docs/kvm/faq/disable_cloud/disable_cloud_2.png){class="glboxshadow"}

---

まだ質問がありますか？ [コミュニティ フォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} にアクセスしてください。
