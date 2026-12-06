import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/mnt/c/Users/justi/Downloads/New_folder/Lab-4/ws4/install/msee22_description'
