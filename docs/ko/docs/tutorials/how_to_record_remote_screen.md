# 원격 화면을 녹화하는 방법 {#how-to-record-remote-screen}

제어 대상 장치의 화면을 녹화하여 동영상 파일을 KVM 장치에 로컬로 저장할 수 있습니다.

SSH를 통해 다음 명령을 실행하여 화면 녹화를 시작하세요:

```bash
ustreamer-dump --sink kvmd::ustreamer::h264 --output - | ffmpeg -use_wallclock_as_timestamps 1 -i pipe: -c:v copy /userdata/media/my_video.mp4
```

녹화한 동영상은 다음 위치에 저장됩니다:

`/userdata/media/my_video.mp4`

[가상 미디어](../tutorials/how_to_share_files_between_controlling_device_and_controlled_device.md) 기능을 통해 동영상 파일을 전송하고 다운로드할 수 있습니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
