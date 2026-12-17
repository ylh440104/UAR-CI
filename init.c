#define _GNU_SOURCE
#include <stdio.h>
#include <unistd.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <fcntl.h>

static void show(const char *path)
{
int fd = open(path, O_RDONLY);
char buf[256];
ssize_t n;
if (fd < 0)
return;
n = read(fd, buf, sizeof(buf) - 1);
close(fd);
if (n <= 0)
return;
buf[n] = 0;
printf("[[%s]] %s\n", path, buf);
}

int main(void)
{
int fd;
mkdir("/proc", 0755);
mkdir("/sys", 0755);
mkdir("/dev", 0755);
mount("proc", "/proc", "proc", 0, 0);
mount("sysfs", "/sys", "sysfs", 0, 0);
mount("devtmpfs", "/dev", "devtmpfs", 0, 0);
fd = open("/dev/ttyAMA0", O_RDWR);
if (fd < 0)
fd = open("/dev/console", O_RDWR);
if (fd >= 0) {
dup2(fd, 0);
dup2(fd, 1);
dup2(fd, 2);
}
setvbuf(stdout, NULL, _IONBF, 0);
show("/proc/version");
show("/proc/sys/kernel/kptr_restrict");
show("/proc/self/attr/current");
show("/proc/sys/kernel/random/boot_id");
printf("[init] drop to 10000\n");
setgid(10000);
setuid(10000);
char *args[] = { "/exploit", NULL };
execve("/exploit", args, NULL);
perror("exec /exploit");
return 1;
}
